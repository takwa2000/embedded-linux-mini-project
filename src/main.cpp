#include <iostream>
#include <fstream>
#include <string>

float read_temperature() {
    std::ifstream file("sensor_data.txt");
    float temp = 0.0;
    if (file.is_open()) {
        file >> temp;
        file.close();
    } else {
        std::cerr << "Error: Cannot open sensor_data.txt" << std::endl;
    }
    return temp;
}

int main() {
    float temp = read_temperature();
    std::cout << "Current temperature: " << temp << " °C" << std::endl;
    return 0;
}
