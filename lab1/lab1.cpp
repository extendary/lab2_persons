
#include <iostream>
#include <sstream>
#include <string>
#include <limits>
#include <cmath>
#include <cstdlib>
using namespace std;
 
class Equation {
public:
    double p, q, r;
 
    Equation(double p, double q, double r) {
        this->p = p;
        this->q = q;
        this->r = r;
    }
 
    void solve() {
        double disc = q * q - 4 * p * r;
        cout << "Дискриминант: " << disc << endl;
        if (disc < 0) {
            cout << "Нет корней" << endl;
            return;
        }
        double root1 = (-q + sqrt(disc)) / (2 * p);
        double root2 = (-q - sqrt(disc)) / (2 * p);
 
        int count = 0;
        if (root1 > 0) count += 2;
        else if (root1 == 0) count += 1;
        if (disc > 0) {
            if (root2 > 0) count += 2;
            else if (root2 == 0) count += 1;
        }
 
        if (count == 0) {
            cout << "Нет корней" << endl;
            return;
        }
        if (root1 >= 0) {
            cout << "x = " << sqrt(root1);
            if (root1 > 0) cout << " " << -sqrt(root1);
            cout << endl;
        }
        if (root2 >= 0 && disc > 0) {
            cout << "x = " << sqrt(root2);
            if (root2 > 0) cout << " " << -sqrt(root2);
            cout << endl;
        }
        cout << "Найдено корней: " << count << endl;
    }
};
 
double readCoef(int argc, char* argv[], int index, string name, bool forbidZero = false) {
    if (argc > index) {
        stringstream ss(argv[index]);
        double value;
        if (ss >> value) {
            if (forbidZero && value == 0) {
                cout << "Коэффициент " << name << " не может быть равен 0 " << endl;
            } else {
                return value;
            }
        } else {
            cout << "Некорректный параметр командной строки для " << name << endl;
        }
    }
 
    double value;
    while (true) {
        cout << name << " = ";
        cin >> value;
        if (cin.eof()) {
            cout << "Ввод прерван  программа завершена." << endl;
            exit(1);
        } else if (cin.fail()) {
            cout << "Ошибка ввода, значение должно быть числом" << endl;
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
        } else if (forbidZero && value == 0) {
            cout << "Коэффициент " << name << " не может быть равен 0" << endl;
        } else {
            return value;
        }
    }
}
 
int main(int argc, char* argv[]) {
    
    double coefA = readCoef(argc, argv, 1, "A", true);
    double coefB = readCoef(argc, argv, 2, "B");
    double coefC = readCoef(argc, argv, 3, "C");
    Equation eq(coefA, coefB, coefC);
    eq.solve();
    return 0;
}
 