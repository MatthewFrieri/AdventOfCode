#include <iostream>
#include <string>
#include <vector>
#include <fstream>
#include <stdexcept>

class BaseAnswer
{
public:
    virtual long long answer() = 0;

protected:
    std::vector<std::string> read_data(std::string filename = "data.txt")
    {
        std::ifstream file(filename);
        if (!file)
        {
            throw std::runtime_error("Can't open file");
        }

        std::vector<std::string> lines;
        std::string line;

        while (std::getline(file, line))
        {
            lines.push_back(line);
        }
        return lines;
    }
};
