#include <iostream>
#include <string>
#include <map>
#include <vector>
#include <algorithm>
#include <fstream>
#include <stdexcept>
#include <ostream>
#include "../base.cpp"

class Part1 : public BaseAnswer
{
protected:
    virtual void sort(std::vector<std::pair<int, int>> &pairs)
    {
        std::sort(pairs.begin(), pairs.end(), [](std::pair<int, int> a, std::pair<int, int> b)
                  { return a.second > b.second; });
    }

public:
    long long answer()
    {
        std::vector<std::string> data = read_data("data.txt");
        std::map<int, int> freq;

        for (auto line : data)
        {
            int n = std::stoi(line);
            freq[n]++;
        }

        std::vector<std::pair<int, int>> pairs(freq.begin(), freq.end());
        sort(pairs);

        return pairs[0].first * pairs[1].first * pairs[2].first;
    }
};

class Part2 : public Part1
{
protected:
    void sort(std::vector<std::pair<int, int>> &pairs)
    {
        std::sort(pairs.begin(), pairs.end(), [](std::pair<int, int> a, std::pair<int, int> b)
                  { return a.second < b.second; });
    }
};

int main()
{
    std::cout << "Part 1: " << Part1().answer() << "\n";
    std::cout << "Part 2: " << Part2().answer() << "\n";
}