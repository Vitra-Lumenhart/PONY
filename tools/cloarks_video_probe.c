/* R043: V4L2 ABI discovery on the retired chassis. No streaming, format writes,
 * motor writes, firmware changes, or image recording. Build on Gram. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <errno.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/ioctl.h>
#include <linux/videodev2.h>

int main(int argc, char **argv) {
    int supported = 0;
    for (int i=1; i<argc; ++i) {
        const char *path=argv[i];
        if (strncmp(path,"/dev/video",10)!=0) continue;
        int fd=open(path,O_RDONLY|O_NONBLOCK);
        if(fd<0) { printf("%s OPEN_ERROR errno=%d\n",path,errno);continue; }
        struct v4l2_capability cap={0};
        if(ioctl(fd,VIDIOC_QUERYCAP,&cap)<0) {
            printf("%s QUERYCAP_ERROR errno=%d\n",path,errno);
            close(fd);continue;
        }
        ++supported;
        unsigned caps=(cap.capabilities & V4L2_CAP_DEVICE_CAPS) ? cap.device_caps : cap.capabilities;
        printf("%s QUERYCAP_PASS driver=%.16s card=%.32s capabilities=%08x\n",
               path,cap.driver,cap.card,caps);
        unsigned types[]={V4L2_BUF_TYPE_VIDEO_CAPTURE,V4L2_BUF_TYPE_VIDEO_CAPTURE_MPLANE};
        for(unsigned j=0;j<sizeof(types)/sizeof(types[0]);++j) {
            unsigned needed=j?V4L2_CAP_VIDEO_CAPTURE_MPLANE:V4L2_CAP_VIDEO_CAPTURE;
            if(!(caps&needed)) continue;
            for(unsigned n=0;n<64;++n){
                struct v4l2_fmtdesc d={0};d.index=n;d.type=types[j];
                if(ioctl(fd,VIDIOC_ENUM_FMT,&d)<0) {
                    printf(" ENUM_END type=%u errno=%d\n",types[j],errno);break;
                }
                unsigned f=d.pixelformat;
                printf(" FORMAT type=%u fourcc=%c%c%c%c description=%.32s\n",
                       types[j],f&255,(f>>8)&255,(f>>16)&255,(f>>24)&255,d.description);
            }
        }
        close(fd);
    }
    printf("QUERYCAP_SUPPORTED=%d\n",supported);
    return supported?0:2;
}
