// White Fang COI 0.1. One reader owns the frame. No device or network access.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#include <errno.h>

typedef struct {
    unsigned photo, light, rag; // frame divisors, zero disables output
} Plan;
typedef struct {
    uint64_t mass, x, y;
    unsigned clipped;
} Spot;
static Plan active={30,2,1}, pending;
static int editing;
static unsigned w=64,h=36;
static uint8_t *image;
static size_t pixels;
static FILE *input;
static uint64_t seq;

static int parse(const char *s,unsigned max,unsigned *dest){
    if(!*s || strspn(s,"0123456789")!=strlen(s)) return 0;
    errno=0;
    unsigned long n=strtoul(s,NULL,10);
    if(errno || n>max) return 0;
    *dest=(unsigned)n;
    return 1;
}
static void fixture(void){
    memset(image,32,pixels);
    memset(image+pixels,128,pixels/2);
    const uint8_t yuv[3][3]={{81,90,240},{165,44,186},{145,54,34}};
    for(unsigned i=0;i<3;i++){
        unsigned x=8+i*20+2*(seq%4),y=8+i*8;
        size_t u=pixels+(y/2)*w+x;
        image[u]=yuv[i][1];image[u+1]=yuv[i][2];
        for(unsigned j=0;j<2;j++) memset(image+(y+j)*w+x,yuv[i][0],2);
    }
}
static int due(unsigned d){return d && (seq-1)%d==0;}
static int frame(void){
    if(input){
        size_t n=fread(image,1,pixels+pixels/2,input);
        if(n!=pixels+pixels/2){
            puts(ferror(input)?"ERR read":n?"ERR truncated":"EOF");
            return 0;
        }
    }else fixture();
    seq++;
    int light=due(active.light),rag=due(active.rag);
    uint64_t sum[32]={0};
    Spot spots[3]={{0}};
    if(light||rag)for(unsigned y=0;y<h;y++)for(unsigned x=0;x<w;x++){
        int Y=image[y*w+x];
        if(light)sum[(y/(h/4))*8+x/(w/8)]+=Y;
        if(!rag||Y<50)continue;
        size_t uv=pixels+(y/2)*w+(x&~1u);
        int u=image[uv]-128,v=image[uv+1]-128,c=298*(Y-16);
        int r=(c+409*v)/256,g=(c-100*u-208*v)/256,b=(c+516*u)/256;
        int k=-1,weight=0;
        if(g>r+32 && g>b+32){k=2;weight=g-(r>b?r:b);}
        else if(r>g+24 && g>b+38 && g*3>r){k=1;weight=g-b;}
        else if(r>g+40 && r>b+40){k=0;weight=r-(g>b?g:b);}
        if(k<0)continue;
        Spot *s=&spots[k];
        if(Y>=235||r>=255||g>=255||b>=255)s->clipped++;
        s->mass+=weight;s->x+=(uint64_t)x*weight;s->y+=(uint64_t)y*weight;
    }
    printf("{\"seq\":%" PRIu64 ",\"source\":\"%s\",\"acquisition_ns\":null",seq,input?"nv12":"synthetic");
    if(due(active.photo)){
        char name[64];
        snprintf(name,sizeof name,"photo-%08" PRIu64 ".pgm",seq);
        FILE *f=fopen(name,"wbx");
        int ok=0;
        if(f){
            ok=fprintf(f,"P5\n%u %u\n255\n",w,h)>0 && fwrite(image,1,pixels,f)==pixels;
            if(fclose(f))ok=0;
        }
        if(ok)printf(",\"luma_photo\":\"%s\"",name);
        else printf(",\"photo_error\":true");
    }
    if(light){
        printf(",\"Y8x4\":[");
        for(int i=0;i<32;i++)printf("%s%u",i?",":"",(unsigned)(sum[i]/(pixels/32)));
        printf("]");
    }
    if(rag){
        printf(",\"centroids\":{");
        for(int i=0;i<3;i++){
            Spot s=spots[i];
            printf("%s\"%c\":",i?",":"","RAG"[i]);
            if(!s.mass)printf("null");
            else printf("{\"x\":%.3f,\"y\":%.3f,\"clip_risk_pixels\":%u}",
                (double)s.x/s.mass,(double)s.y/s.mass,s.clipped);
        }
        printf("}");
    }
    puts("}");
    return 1;
}
static void command(char *line){
    char key[16],arg[16],extra;
    unsigned n;
    if(!strcmp(line,"caps")){
        puts("OK replay Y8x4 centroids pgm no_hardware no_network");return;
    }
    if(!strcmp(line,"status")){
        printf("OK %ux%u photo=%u light=%u rag=%u editing=%d\n",w,h,active.photo,active.light,active.rag,editing);return;
    }
    if(!strcmp(line,"begin")&&!editing){pending=active;editing=1;}
    else if(!strcmp(line,"abort")&&editing)editing=0;
    else if(!strcmp(line,"commit")&&editing){active=pending;editing=0;}
    else if(!strcmp(line,"restore")){active=(Plan){30,2,1};editing=0;}
    else if(!strncmp(line,"set ",4)&&sscanf(line,"set %15s %15s %c",key,arg,&extra)==2&&parse(arg,10000,&n)){
        Plan *p=editing?&pending:&active;
        if(!strcmp(key,"photo"))p->photo=n;
        else if(!strcmp(key,"light"))p->light=n;
        else if(!strcmp(key,"rag"))p->rag=n;
        else goto bad;
    }else if(!strncmp(line,"run ",4)&&!editing&&parse(line+4,10000,&n)&&n){
        while(n--)if(!frame())return;
    }else goto bad;
    puts("OK");return;
bad:
    if(editing){editing=0;puts("ERR aborted");}
    else puts("ERR unsupported_or_invalid");
}
int main(int argc,char **argv){
    if(argc==4){
        if(!parse(argv[2],8192,&w)||!parse(argv[3],8192,&h)||!w||!h||w%8||h%4)return 2;
        input=fopen(argv[1],"rb");if(!input){perror("input");return 2;}
    }else if(argc!=1){fprintf(stderr,"coi [file.nv12 width height]\n");return 2;}
    pixels=(size_t)w*h;
    image=malloc(pixels+pixels/2);if(!image)return 2;
    char line[128];
    while(fgets(line,sizeof line,stdin)){
        char *e=strchr(line,'\n');
        if(!e){int ch;while((ch=getchar())!='\n'&&ch!=EOF){}editing=0;puts("ERR line");}
        else{*e=0;if(!strcmp(line,"quit"))break;command(line);}
        fflush(stdout);
    }
    free(image);if(input)fclose(input);
    return 0;
}
