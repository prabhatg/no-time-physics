from pathlib import Path
s=Path('mixed.cpp').read_text()
s=s.replace('struct State{','''
struct Cell{double k,a,b,c,d;};
vector<Cell> table;
double tr(double Q){
 if(Q<table.front().k)return 0;
 auto t=upper_bound(table.begin(),table.end(),Q,[](double x,const Cell &c){return x<c.k;})-1;
 double z=Q-t->k;
 return ((t->a*z+t->b)*z+t->c)*z+t->d;
}
struct State{
 double heat=0;''')
s=s.replace('return {q+s','return {heat+s*v.heat,q+s').replace('return {l,','double F=tr(heat);return {h*(F-4*heat),l,').replace('4*U()-2*K()-Y','4*U()-2*K()+F-Y').replace('-4*h*b,','h*(F-4*b),').replace('6*K()+4*b','6*K()+4*b-F')
s=s.replace('s.b=E+B','s.heat=Q;s.b=E+B').replace(' double N=s.N;','').replace('Q*=exp(4*(N-s.N));','Q=s.heat;').replace('State s={1.', 'State s={0,1.').replace('assert(argc==9);','''assert(argc==10);
 FILE *f=fopen(argv[9],"r"); Cell cell;
 while(fscanf(f,"%lf%lf%lf%lf%lf",&cell.k,&cell.a,&cell.b,&cell.c,&cell.d)==5)table.push_back(cell);
 fclose(f);assert(table.size()>50000);''')
Path('visible.cpp').write_text(s)
