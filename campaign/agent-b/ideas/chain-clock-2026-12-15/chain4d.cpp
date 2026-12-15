// Longest chain and its mid-time transverse wander in a d-dimensional Poisson-sprinkled causal diamond (density 1).
// usage: chain4d d N trials seed   -> prints one line per trial: L wander T
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
int main(int argc, char** argv) {
  int d = atoi(argv[1]); double N = atof(argv[2]); int trials = atoi(argv[3]); unsigned seed = atoi(argv[4]);
  double vu = d == 2 ? 0.5 : d == 3 ? M_PI / 12 : M_PI / 24;
  double T = pow(N / vu, 1.0 / d);
  std::mt19937_64 g(seed);
  std::uniform_real_distribution<double> U(0, 1);
  std::poisson_distribution<long> P(N);
  for (int tr = 0; tr < trials; ++tr) {
    long n = P(g);
    std::vector<std::array<double, 4>> p; p.reserve(n);
    while ((long)p.size() < n) {
      std::array<double, 4> q{}; q[0] = U(g) * T; double r2 = 0;
      for (int k = 1; k < d; ++k) { q[k] = (2 * U(g) - 1) * T / 2; r2 += q[k] * q[k]; }
      double r = sqrt(r2);
      if (r < q[0] && r < T - q[0]) p.push_back(q);
    }
    std::sort(p.begin(), p.end(), [](auto& a, auto& b) { return a[0] < b[0]; });
    std::vector<int> L(n, 1), par(n, -1);
    for (long i = 0; i < n; ++i) {
      int best = 0, bj = -1;
      for (long j = 0; j < i; ++j) {
        if (L[j] <= best) continue;
        double dt = p[i][0] - p[j][0], dx2 = 0;
        for (int k = 1; k < d; ++k) { double e = p[i][k] - p[j][k]; dx2 += e * e; }
        if (dt * dt > dx2 && L[j] > best) { best = L[j]; bj = j; }
      }
      if (bj >= 0) { L[i] = best + 1; par[i] = bj; }
    }
    long k = std::max_element(L.begin(), L.end()) - L.begin();
    int Lmax = L[k] + 1;  // + top tip (bottom tip counted in L=1 base)
    double bestdt = 1e300, w = 0;
    for (long c = k; c >= 0; c = par[c]) {
      double dt = fabs(p[c][0] - T / 2);
      if (dt < bestdt) { bestdt = dt; double r2 = 0; for (int q = 1; q < d; ++q) r2 += p[c][q] * p[c][q]; w = sqrt(r2); }
    }
    printf("%d %.6f %.6f\n", Lmax, w, T);
  }
}
