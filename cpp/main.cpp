#include <iostream>
#include <vector>
#include <utility>
using Point=std::pair<int,int>;
std::vector<Point> route(Point s,Point d){std::vector<Point> r{s};while(s.first!=d.first){s.first+=d.first>s.first?1:-1;r.push_back(s);}while(s.second!=d.second){s.second+=d.second>s.second?1:-1;r.push_back(s);}return r;}
int main(){for(auto [x,y]:route({0,0},{3,2}))std::cout<<x<<','<<y<<'\n';}
