#include <iostream>
#include <string>
#include <vector>
#include <map>
#include <algorithm>

using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n;
    if (!(cin >> n)) return 0;

    map<string, vector<int>> sensor_data;

    for (int i = 0; i < n; ++i) {
        string name;
        int value;
        cin >> name >> value;
        sensor_data[name].push_back(value);
    }
    for (auto& pair : sensor_data) {
        sort(pair.second.begin(), pair.second.end());
    }

    int m;
    if (!(cin >> m)) return 0;

    for (int i = 0; i < m; ++i) {
        string query;
        cin >> query;

        auto it = sensor_data.find(query);
        if (it == sensor_data.end()) {
            cout << "no data\n";
        } else {
            const vector<int>& values = it->second;
            int size = values.size();
            int median_index = (size - 1) / 2;
            cout << values[median_index] << "\n";
        }
    }

    return 0;
}