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

class Solution
{
public:
    int numberOfSubstrings(string s)
    {
        int n = s.size();
        vector<int> zeroes, ones, nextzero(n);

        int one = 0, zero = 0;
        int next = -1;
        for (int i = 0; i < n; ++i)
        {
            if (s[i] == '1')
                one++;
            else
                zero++;
            zeroes.push_back(zero);
            ones.push_back(one);
            nextzero[n - i - 1] = next;
            if (s[n - i - 1] == '0')
                next = n - i - 1;
        }

        int ans = 0;
        for (int i = 0; i < n; ++i)
        {
            int onei = 0, zeroi = 0;
            if (i - 1 >= 0)
            {
                onei = ones[i - 1];
                zeroi = zeroes[i - 1];
            }

            int j = i;
            int temp = 0;
            while (j < n)
            {

                one = ones[j] - onei;
                zero = zeroes[j] - zeroi;
                if (one >= zero * zero)
                {

                    int jnext = nextzero[j];

                    if (jnext == -1)
                    {
                        temp = max(temp, n - j);
                        // if(s[j]=='0') ans--;
                        j = n;
                    }
                    else
                    {
                        temp = max(temp, jnext - i);
                        j = jnext;
                    }
                }
                else
                {
                    int needed = zero * zero - one;
                    j += needed;
                }
            }
            ans += temp;
        }
        return ans;
    }
};

class Solution
{
public:
    int numSub(string s)
    {
        int MOD = 1e9 + 7;
        int n = s.size();
        int temp = 0;
        int ans = 0;

        for (int i = 0; i < n; ++i)
        {
            if (s[i] == '1')
            {
                temp++;
            }
            else
            {
                ans = (ans + (temp * (temp + 1) / 2) % MOD) % MOD;
                temp = 0;
            }
        }

        ans = (ans + (temp * (temp + 1) / 2) % MOD) % MOD;

        return ans;
    }
};

class Solution
{
public:
    bool kLengthApart(vector<int> &nums, int k)
    {
        int n = nums.size();
        int prev = 0;
        for (int i = 1; i < n; ++i)
        {

            if (nums[i] == 1)
            {
                if (i - prev - 1 < k)
                    return false;
                prev = i;
            }
        // }

        return true;
    }
}
};

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    return 0;
}