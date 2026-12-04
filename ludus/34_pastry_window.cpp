#include <bits/stdc++.h>

using namespace std;

int main() {
    int n, c;
    cin >> n >> c;

    vector<int> arr;
    for(int i=0; i<n; i++) {
        int curr;
        cin >> curr;
        arr.push_back(curr);
    }

    int l, r, best;
    l = 0;
    r = 0;
    best = 0;
    int sum = 0;
    while(l < n && r < n) {
        int curr = arr[r];
        if((sum + curr) <= c) {
            best = max(r-l+1, best);
            r += 1;
            sum += curr;
        }
        else {
            sum -= arr[l];
            l += 1;
            if (l > r) {
                r = l;
                sum = 0;
            }
        }
    }
    cout << best;
}