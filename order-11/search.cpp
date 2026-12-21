#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
constexpr int n=11,E=165,B=6930;
array<array<int,3>,E> tri;
int ix[n][n][n];
vector<array<int,8>> blocks;
vector<int> inc[E];
void mk(){
 int q=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){tri[q]={i,j,k}; ix[i][j][k]=q++;}
 for(int m=0;m<(1<<n);m++)if(__builtin_popcount((unsigned)m)==6){
  vector<int> v; for(int i=0;i<n;i++)if(m>>i&1)v.push_back(i);
  for(int j=1;j<6;j++){
   vector<int> w;for(int r=1;r<6;r++)if(r!=j) w.push_back(v[r]);
   for(int k=1;k<4;k++){
    int p[3][2]={{v[0],v[j]},{w[0],w[k]},{-1,-1}}, t=0;
    for(int r=1;r<4;r++)if(r!=k)p[2][t++]=w[r];
    array<int,8> b;
    for(int z=0;z<8;z++){array<int,3> a={p[0][z&1],p[1][z>>1&1],p[2][z>>2&1]};sort(a.begin(),a.end());b[z]=ix[a[0]][a[1]][a[2]];inc[b[z]].push_back(blocks.size());}
    blocks.push_back(b);
   }
  }
 }
 if(blocks.size()!=B) abort();
}
int main(int argc,char**argv){
 if(argc<5)return 1; mk(); uint64_t seed=stoull(argv[1]);int want=atoi(argv[2]), secs=atoi(argv[3]);
 mt19937_64 rng(seed); auto r=[&](int z){return (int)(rng()%z);};
 auto time0=chrono::steady_clock::now(); auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-time0).count();};
 array<int,E> state{}, perm; array<int,B> count{}; int loss=0;
 vector<int> in,out; array<int,E> pos;
 for(int i=0;i<E;i++)perm[i]=i;
 auto flip=[&](int e){int d=state[e]?-1:1; for(int b:inc[e]){int old=count[b];count[b]+=d; loss+=(count[b]==8)-(old==8);} state[e]^=1;};
 array<int,E> best{}; int bestloss=B;
 if(argc>=6){ifstream f(argv[5]);int a,b,c;while(f>>a>>b>>c){if(a<1 || b<=a || c<=b || c>n)abort();best[ix[a-1][b-1][c-1]]=1;}}
 uint64_t attempts=0; int rounds=0;
 while(elapsed()<secs){
  rounds++;
  int nbest=accumulate(best.begin(),best.end(),0); count.fill(0); state.fill(0); loss=0; in.clear();out.clear();shuffle(perm.begin(),perm.end(),rng);
  if(nbest>=want-12 && (rounds==1 || r(4)!=0)){
   for(int i=0;i<E;i++)if(best[i])flip(i);
   int perturb=rounds==1?0:1+r(15); for(int i:perm)if(perturb && state[i]){flip(i);nbest--;perturb--;}
   for(int i:perm)if(nbest>want && state[i]){flip(i);nbest--;}
   for(int i:perm)if(nbest<want && !state[i]){flip(i);nbest++;}
  } else for(int i=0;i<want;i++)flip(perm[i]);
  for(int i=0;i<E;i++){auto &v=state[i]?in:out;pos[i]=v.size();v.push_back(i);}
  const int L=80000+r(240000); const double top=0.8+0.1*r(15), end=0.08+0.02*r(12); double table[120];
  for(int step=0;step<L;step++){
   if(loss<bestloss){bestloss=loss;best=state;cerr<<"m="<<want<<" loss="<<loss<<" sec="<<elapsed()<<" attempts="<<attempts<<'\n';ofstream f(argv[4]);for(int i=0;i<E;i++)if(state[i])f<<tri[i][0]+1<<' '<<tri[i][1]+1<<' '<<tri[i][2]+1<<'\n';if(!loss)return 0;}
   if((step&255)==0){double t=top*pow(end/top,(double)step/L);for(int k=0;k<120;k++)table[k]=exp(-k/t);if(elapsed()>=secs)break;}
   attempts++;
   int u=in[r(in.size())],v=out[r(out.size())];
   if(loss && r(2)==0)for(int i=0;i<30;i++){int b=r(B);if(count[b]==8){u=blocks[b][r(8)];break;}}
   int old=loss, lossminus=0, lossplus=0;
   for(int b:inc[u])if(count[b]==8)lossminus++;
   for(int b:inc[v])if(count[b]==7){bool hit=false;for(int e:blocks[b])if(e==u){hit=true;break;}lossplus+=!hit;}
   int d=lossplus-lossminus;
   if(d<=0 || (d<120 && generate_canonical<double,53>(rng)<table[d])){flip(u);flip(v);if(loss!=old+d)abort();int a=pos[u],b=pos[v];in[a]=v;out[b]=u;pos[u]=b;pos[v]=a;}
  }
 }
 cerr<<"END seed="<<seed<<" m="<<want<<" minloss="<<bestloss<<" seconds="<<elapsed()<<" rounds="<<rounds<<" attempts="<<attempts<<'\n';
 return 2;
}
