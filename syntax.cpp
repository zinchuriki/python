#include <bits/stdc++.h>
using namespace std;

class Solution
{
public:
    vector<vector<int>> rangeAddQueries(int n, vector<vector<int>> &queries)
    {
        vector<vector<int>> ans(n, vector<int>(n, 0));
        vector<int> x(n, 0), y(n, 0);

        int m = queries.size();

        for (int i = 0; i < m; ++i)
        {
            int row1 = queries[i][0];
            int row2 = queries[i][2];
            int col1 = queries[i][1];
            int col2 = queries[i][3];
            for (int j = row1; j <= row2; ++j)
            {
                ans[j][col1]++;
                if (col2 + 1 < n)
                    ans[j][col2 + 1]--;
            }
        }

        int temp = 0;

        for (int i = 0; i < n; ++i)
        {
            for (int j = 1; j < n; ++j)
            {
                ans[i][j] += ans[i][j - 1];
            }
        }
        return ans;
    }
};

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    return 0;
}