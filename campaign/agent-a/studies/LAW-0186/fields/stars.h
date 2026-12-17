using Vec=array<double,3>;
struct Mode{
 int j;
 Vec p,q,a,b;
 vector<C> phase;
 array<C,3> center;
};
double magnitude(Vec v){return sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);}
vector<Mode> modes(Box &g){
 vector<Mode> M;
 for(int j=0;j<2;j++){
    array<int,3> r=j?array<int,3>{1,2,3}:array<int,3>{0,1,1};
    do{
        for(int mask=0;mask<8;mask++){
            int u=-1,v=-1;
            bool skip=false;
            Mode k;k.j=j;
            for(int i=0;i<3;i++){
                if(!r[i]&&(mask>>i&1))skip=true;
                if(r[i]&&u<0){if(mask>>i&1)skip=true;u=i;}
                else if(r[i]&&v<0)v=i;
                double p=r[i]*2*pi/g.L*((mask>>i&1)?-1:1);
                k.p[i]=p;k.q[i]=2*sin(p/2);
            }
            if(skip)continue;
            if(j)for(int i=0;i<3;i++){if(r[i]==1)u=i;if(r[i]==2)v=i;}
            k.a={};k.a[u]=k.q[v];k.a[v]=-k.q[u];
            double z=magnitude(k.a);
            for(auto &a:k.a)a/=z;
            for(int i=0;i<3;i++){
                int l=(i+1)%3,m=(i+2)%3;
                k.b[i]=(k.q[l]*k.a[m]-k.q[m]*k.a[l])/magnitude(k.q);
                k.center[i]=polar(1.,-(k.p[l]+k.p[m])/2);
            }
            assert(abs(magnitude(k.b)-1)<1e-10);
            for(int x=0;x<g.N;x++)k.phase.push_back(polar(1.,-(k.p[0]*(x%g.L)+k.p[1]*(x/g.L%g.L)+k.p[2]*(x/g.L/g.L))));
            M.push_back(k);
        }
    }while(next_permutation(r.begin(),r.end()));
 }
 assert(M.size()==30&&M[5].j==0&&M[6].j==1);return M;
}
