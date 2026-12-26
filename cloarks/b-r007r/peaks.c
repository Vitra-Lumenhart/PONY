// Process decoded RGB24. Output candidate centers and local contrast measurements.
#include <stdio.h>
#include <stdlib.h>
static int max(int a,int b){return a>b?a:b;}
static int peak(unsigned char *p){return max(p[0],max(p[1],p[2]));}
int main(int argc,char **argv){
 if(argc!=3)return 2;
 int w=atoi(argv[1]),h=atoi(argv[2]);
 if(w<20||h<20||w>4096||h>4096)return 2;
 unsigned char *im=malloc(3*w*h);
 if(!im||fread(im,3,w*h,stdin)!=(size_t)(w*h))return 3;
 int count=0;
 for(int y=4;y<h-4;y++)for(int x=4;x<w-4;x++){
  unsigned char *p=im+3*(y*w+x);
  int v=peak(p);
  if(p[0]<235 || p[1]<170 || p[2]<150)continue;
  for(int j=-4;j<=4;j++)for(int i=-4;i<=4;i++){
   int d=j*w+i,q=peak(p+3*d);
   unsigned char *a=p+3*d; int diff=a[0]+a[1]+a[2]-p[0]-p[1]-p[2];
   if(q>v||(q==v&&(diff>0||(diff==0&&d<0))))goto skip;
  }
  for(int radius=4;radius<=32;radius*=2){
   if(x<radius||y<radius||x+radius>=w||y+radius>=h)break;
   int bg[3]={0},n=0,dim=0;
   for(int j=-radius;j<=radius;j++)for(int i=-radius;i<=radius;i++){
    if(max(abs(i),abs(j))!=radius)continue;
    unsigned char *q=p+3*(j*w+i);
    n++; dim+=peak(q)+38<v;
    for(int k=0;k<3;k++)bg[k]+=q[k];
   }
   if(dim*100<92*n)continue;
   // A bright white core may carry color only in its surrounding pixels.
   int sum[3]={0},used=0;
   for(int j=-radius+1;j<radius;j++)for(int i=-radius+1;i<radius;i++){
    unsigned char *q=p+3*(j*w+i);
    int red=q[0]-bg[0]/n;
    if(red<45 || q[0]<125 || q[0]-max(q[1],q[2])<55)continue;
    used++;
    for(int k=0;k<3;k++)sum[k]+=q[k]-bg[k]/n;
   }
   int r=sum[0],g=sum[1],b=sum[2];
   if(v<190||used<3||r<75*used||max(g,b)*10>6*r)continue;
   char c='R';
   printf("%c %d %d %d %d %d %d %d %d\n",c,x,y,v,r,g,b,used,radius);
   if(++count==4096){free(im);return 4;}
   break;
  }
  skip: ;
 }
 free(im);return 0;
}
