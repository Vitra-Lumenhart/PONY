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
 for(int y=8;y<h-8;y++)for(int x=8;x<w-8;x++){
  unsigned char *p=im+3*(y*w+x);
  int v=peak(p);
  if(v<150)continue;
  for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){
   int d=j*w+i,q=peak(p+3*d);
   if(q>v||(q==v&&d<0))goto skip;
  }
  for(int radius=4;radius<=8;radius*=2){
   int bg[3]={0},n=0,dim=0;
   for(int j=-radius;j<=radius;j++)for(int i=-radius;i<=radius;i++){
    if(max(abs(i),abs(j))!=radius)continue;
    unsigned char *q=p+3*(j*w+i);
    n++; dim+=peak(q)+38<v;
    for(int k=0;k<3;k++)bg[k]+=q[k];
   }
   if(dim*100<92*n)continue;
   int sum[3]={0},used=0;
   for(int j=-radius/2;j<=radius/2;j++)for(int i=-radius/2;i<=radius/2;i++){
    unsigned char *q=p+3*(j*w+i);
    if(peak(q)<v-85||(q[0]>=248&&q[1]>=248&&q[2]>=248))continue;
    used++;
    for(int k=0;k<3;k++)sum[k]+=q[k]-bg[k]/n;
   }
   int r=sum[0],g=sum[1],b=sum[2];
   char c='U';
   if(used&&r>35*used&&r>b+22*used&&g*10<4*r)c='R';
   else if(used&&r>35*used&&r>=g&&10*g>=4*r&&g>b+16*used)c='A';
   else if(used&&g>35*used&&g>max(r,b)+22*used)c='G';
   printf("%c %d %d %d %d %d %d %d %d\n",c,x,y,v,r,g,b,used,radius);
   if(++count==4096){free(im);return 4;}
   break;
  }
  skip: ;
 }
 free(im);return 0;
}
