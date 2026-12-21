/*
 * PONY offline SH3001 replay: original Vitra integration of MIT-licensed
 * xioTechnologies Fusion. Consumes pre-calibrated, body-frame CSV only.
 * No I2C, servo, Wi-Fi, or network access. No navigation control.
 */
#include "Fusion.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

typedef struct { double t; FusionVector acc, gyro; int stationary; } Sample;
static int parse(char *line, Sample *s) {
    char extra;
    int n=sscanf(line,"%lf,%f,%f,%f,%f,%f,%f,%d %c",&s->t,
                 &s->acc.array[0],&s->acc.array[1],&s->acc.array[2],
                 &s->gyro.array[0],&s->gyro.array[1],&s->gyro.array[2],
                 &s->stationary,&extra);
    if(n!=8 || !isfinite(s->t) || (s->stationary!=0 && s->stationary!=1)) return 0;
    for(int i=0;i<3;i++) if(!isfinite(s->acc.array[i]) || !isfinite(s->gyro.array[i])) return 0;
    return 1;
}
static int error_at(size_t line,const char *why){
    fprintf(stderr,"REPLAY REJECT line %zu: %s\n",line,why);return 2;
}
int main(int argc,char **argv){
    if(argc!=2){fprintf(stderr,"Usage: pony_imu_replay NOMINAL_HZ < body.csv > attitude.csv\n");return 2;}
    char *e; double hz=strtod(argv[1],&e);
    if(*e||!isfinite(hz)||hz<5||hz>500)return error_at(0,"invalid nominal rate");
    char line[512];
    if(!fgets(line,sizeof line,stdin))return error_at(1,"missing CSV header");
    line[strcspn(line,"\r\n")]=0;
    if(strcmp(line,"t_s,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps,stationary"))return error_at(1,"wrong units/frame header");
    FusionAhrs ahrs;FusionAhrsInitialise(&ahrs);
    FusionAhrsSettings settings=fusionAhrsDefaultSettings;
    settings.sampleRate=(float)hz;settings.gyroscopeRange=2000;
    settings.accelerationRejection=10;settings.rejectionTimeout=5;
    FusionAhrsSetSettings(&ahrs,&settings);
    FusionBias bias;FusionBiasInitialise(&bias);
    FusionBiasSettings bs=fusionBiasDefaultSettings;bs.sampleRate=(float)hz;
    bs.stationaryPeriod=3;bs.stationaryThreshold=.5f;FusionBiasSetSettings(&bias,&bs);
    size_t rows=0,cal=0,out=0;double prev=0,sum[3]={0},m2[3]={0};int qualified=0;
    double cal_needed=ceil(3.0*hz); int was_rest=0;
    Sample s;
    puts("t_s,qw,qx,qy,qz,roll_deg,pitch_deg,yaw_relative_deg,accel_norm_g,accel_rejected,startup,yaw_absolute_observable");
    while(fgets(line,sizeof line,stdin)){
        rows++;if(!parse(line,&s))return error_at(rows+1,"malformed or nonfinite sample");
        double dt=rows==1?1.0/hz:s.t-prev;
        if(rows>1 && (dt<.5/hz||dt>1.5/hz))return error_at(rows+1,"nonmonotonic timestamp or sample gap; split recording");
        prev=s.t;
        float an=FusionVectorNorm(s.acc),gn=FusionVectorNorm(s.gyro);
        if(!isfinite(an)||!isfinite(gn)||an>16.0f||gn>1960.0f)return error_at(rows+1,"overrange");
        if(!qualified){
            if(!s.stationary||fabsf(an-1.0f)>.08f||gn>5.0f)return error_at(rows+1,"initial 3 s require externally confirmed rest near 1 g");
            cal++;
            for(int i=0;i<3;i++){double d=s.gyro.array[i]-sum[i];sum[i]+=d/cal;m2[i]+=d*(s.gyro.array[i]-sum[i]);}
            if(cal>=cal_needed){
                for(int i=0;i<3;i++)if(sqrt(m2[i]/(cal-1))>.2)return error_at(rows+1,"stationary gyro variance too high");
                FusionVector off={.array={(float)sum[0],(float)sum[1],(float)sum[2]}};
                FusionBiasSetOffset(&bias,off);qualified=1;
                fprintf(stderr,"CALIBRATION synthetic/bench rest bias dps: %.5f %.5f %.5f (%zu samples)\n",sum[0],sum[1],sum[2],cal);
            }
            continue;
        }
        /* Bias adaptation only with explicit rest annotation and near-gravity norm.
           When that is not established, never use a moving sample to estimate bias. */
        FusionVector g;
        if(s.stationary&&fabsf(an-1.0f)<.08f){
            g=FusionBiasUpdate(&bias,s.gyro);was_rest=1;
        } else {
            FusionVector saved=FusionBiasGetOffset(&bias);
            g=FusionVectorSubtract(s.gyro,saved);
            if(was_rest){FusionBiasInitialise(&bias);FusionBiasSetSettings(&bias,&bs);FusionBiasSetOffset(&bias,saved);}
            was_rest=0;
        }
        int gate=(an<.75f||an>1.25f);
        FusionAhrsSetSamplePeriod(&ahrs,(float)dt);
        FusionAhrsUpdateNoMagnetometer(&ahrs,g,gate?FUSION_VECTOR_ZERO:s.acc);
        FusionQuaternion q=FusionAhrsGetQuaternion(&ahrs);
        FusionEuler angles=FusionQuaternionToEuler(q);
        FusionAhrsInternalStates states=FusionAhrsGetInternalStates(&ahrs);
        FusionAhrsFlags flags=FusionAhrsGetFlags(&ahrs);
        for(int i=0;i<4;i++)if(!isfinite(q.array[i]))return error_at(rows+1,"nonfinite attitude");
        printf("%.6f,%.8f,%.8f,%.8f,%.8f,%.5f,%.5f,%.5f,%.5f,%d,%d,0\n",
               s.t,q.array[0],q.array[1],q.array[2],q.array[3],angles.angle.roll,angles.angle.pitch,angles.angle.yaw,an,gate||states.accelerometerIgnored,flags.startup);
        out++;
    }
    if(!qualified||!out)return error_at(rows+1,"incomplete record");
    fprintf(stderr,"REPLAY PASS %zu output samples; yaw is relative, never an absolute heading\n",out);
    return 0;
}
