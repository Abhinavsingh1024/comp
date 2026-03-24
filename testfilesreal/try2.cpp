#include <iostream>

class MemStack {
    int sp_pointer;
    int stack_arr[100];

public:
    MemStack() { 
        sp_pointer = -1; 
    }

    bool insert_data(int val) {
        if (sp_pointer >= 99) {
            return false;
        }
        sp_pointer = sp_pointer + 1;
        stack_arr[sp_pointer] = val;
        return true;
    }

    int remove_data() {
        if (sp_pointer < 0) {
            return 0;
        }
        int val = stack_arr[sp_pointer];
        sp_pointer = sp_pointer - 1;
        return val;
    }
};

int main() {
    MemStack myStack;
    myStack.insert_data(20);
    myStack.insert_data(40);
    std::cout << "Popped: " << myStack.remove_data() << "\n";
    return 0;
}