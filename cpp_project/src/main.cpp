#include <iostream>
#include "calculator.h"

int main() {
    int a = 5, b = 3;
    
    std::cout << "Adding " << a << " and " << b << ": " << Calculator::add(a, b) << std::endl;
    std::cout << "Multiplying " << a << " and " << b << ": " << Calculator::multiply(a, b) << std::endl;
    
    return 0;
}