#include <string>
#include <vector>
#include <unordered_map>
#include "../base.cpp"

class Part1 : public BaseAnswer
{
public:
    std::string program = read_data("data.txt")[0];
    std::unordered_map<char, int> idx_map = {
        {'r', 0},
        {'o', 1},
        {'y', 2},
        {'g', 3},
        {'b', 4},
        {'v', 5}};

    long long answer()
    {
        int res = 0;
        char prev = 'r';
        for (char c : program)
        {
            if (idx_map[prev] < idx_map[c])
            {
                res += idx_map[c] - idx_map[prev];
            }
            else
            {
                res += 6 - idx_map[prev];
                res += idx_map[c];
            }
            prev = c;
        }
        return res;
    }
};

class Part2 : public Part1
{
public:
    long long answer()
    {
        std::unordered_map<char, int> freq;
        for (char c : program)
        {
            freq[c]++;
        }

        int res = 0;
        char prev = 'r';
        for (char c : "rvbgyo")
        {
            if (!freq.contains(c))
            {
                continue;
            }

            res += 6 - (idx_map[prev] + 6 - idx_map[c]) % 6;
            res += 6 * (freq[c] - 1);
            prev = c;
        }
        return res;
    }
};

int main()
{
    std::cout << "Part 1: " << Part1().answer() << "\n";
    std::cout << "Part 2: " << Part2().answer() << "\n";
}