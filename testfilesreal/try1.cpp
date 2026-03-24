#include <iostream>
#define MAX 100
using namespace std;

class MicroStack {
    int top;
    int memory[MAX];

public:
    MicroStack() { 
        top = -1; 
    }

    bool push(int data) {
        if (top >= (MAX - 1)) return false;
        memory[++top] = data;
        return true;
    }

    int pop() {
        if (top < 0) return 0;
        return memory[top--];
    }
};

int main() {
    MicroStack sp;
    sp.push(20);
    sp.push(40);
    cout << "Popped: " << sp.pop() << endl;
    return 0;
}