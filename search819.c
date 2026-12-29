#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static uint64_t rs;
static uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int score(int*A,int m,int N){
 int seen[512]={0};int s=0;
 for(int i=0;i<m;i++)for(int j=i;j<m;j++){int t=A[i]+A[j];if(t<=N&&!seen[t]){seen[t]=1;s++;}}
 return s;
}
int main(int argc,char**argv){
 int N=atoi(argv[1]); long long iters=atoll(argv[2]); rs=strtoull(argv[3],0,10)|1;
 int m=14; int A[14],bestA[14];
 // init from argv4 comma list or random
 if(argc>4){char *p=argv[4];for(int i=0;i<m;i++){A[i]=strtol(p,&p,10);if(*p==',')p++;}}
 else {int used[512]={0};for(int i=0;i<m;i++){int v;do{v=1+rnd()%N;}while(used[v]);used[v]=1;A[i]=v;}}
 int cur=score(A,m,N),best=cur;memcpy(bestA,A,sizeof A);
 for(long long it=0;it<iters;it++){
  double T=1.5*pow(0.01/1.5,(double)it/iters);
  int i=rnd()%m;int old=A[i];int v=1+rnd()%N;
  int dup=0;for(int j=0;j<m;j++)if(j!=i&&A[j]==v)dup=1;
  if(dup)continue;
  A[i]=v;int ns=score(A,m,N);
  if(ns>=cur || (rnd()%1000000)/1000000.0<exp((ns-cur)/T)){cur=ns;
   if(ns>best){best=ns;memcpy(bestA,A,sizeof A);printf("it=%lld score=%d\n",it,best);fflush(stdout);}
  } else A[i]=old;
 }
 // sort best
 for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)if(bestA[i]>bestA[j]){int t=bestA[i];bestA[i]=bestA[j];bestA[j]=t;}
 printf("RESULT N=%d score=%d A=",N,best);
 for(int i=0;i<m;i++)printf("%d%s",bestA[i],i<m-1?",":"");
 printf("\n");
 return 0;
}
