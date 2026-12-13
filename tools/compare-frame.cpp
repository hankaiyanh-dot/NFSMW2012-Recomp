// Compare a region of two private QA frames. Output mean absolute RGB error.
#include <CoreGraphics/CoreGraphics.h>
#include <ImageIO/ImageIO.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <array>
using Pixels = std::array<unsigned char,320*180*4>;
bool read_img(const char* path,Pixels &out) {
 auto u=CFURLCreateFromFileSystemRepresentation(nullptr,(const UInt8*)path,strlen(path),false);
 auto src=CGImageSourceCreateWithURL(u,nullptr);CFRelease(u);
 if(!src)return false;
 auto img=CGImageSourceCreateImageAtIndex(src,0,nullptr);CFRelease(src);
 if(!img)return false;
 auto cs=CGColorSpaceCreateDeviceRGB();
 auto c=CGBitmapContextCreate(out.data(),320,180,8,320*4,cs,kCGImageAlphaPremultipliedLast);
 CGContextSetInterpolationQuality(c,kCGInterpolationMedium);
 CGContextDrawImage(c,CGRectMake(0,0,320,180),img);
 CGContextRelease(c);CGColorSpaceRelease(cs);CGImageRelease(img);return true;
}
int main(int argc,char **argv){
 Pixels a{},b{};
 if(argc!=7||!read_img(argv[1],a)||!read_img(argv[2],b))return 1;
 int x0=atoi(argv[3]),y0=atoi(argv[4]),x1=atoi(argv[5]),y1=atoi(argv[6]);
 if(x0<0||x1>320||y0<0||y1>180||x0>=x1||y0>=y1)return 2;
 double sum=0;
 for(int y=y0;y<y1;++y)for(int x=x0;x<x1;++x)for(int k=0;k<3;++k){
    auto i=(y*320+x)*4+k;sum+=abs(a[i]-b[i]);
 }
 printf("%.3f\n",sum/(3*(x1-x0)*(y1-y0)));return 0;
}
