/*Q1-Write a C++ to calculate the electricity bill of a user according to the below
criteria:
Input: The program prompts the user to enter their name and the number of units
consumed.
Charges Calculation:
For the first 100 units, the charge is 60 paise per unit.
For the next 200 units, the charge is 80 paise per unit.
For units beyond 300, the charge is 90 paise per unit.
A minimum charge of Rs 50 is applied if the total charge is less than Rs 50.
If the charge exceeds Rs 300, a 15% surcharge is added.
Output: The program displays the user's name,the number of units consumed,and the total charges in a currency format with two decimal points. */
#include <iostream>
using namespace std;
int main()
{
  cout << "Enter the name\n";
  string name;
  getline(cin, name);
  int n;
  cout << "Enter the no of units\n";
  cin >> n;
  float sum = 0;
  if (n <= 100)
    sum = n * 0.60;
  else if (n > 100 && n <= 300)
    sum = 100 * 0.60 + (n - 100) * 0.80;
  else if (n > 300)
    sum = 100 * 0.60 + 200 * 0.80 + (n - 300) * 0.90;
  if (sum < 50)
    sum += 50;
  if (sum > 300)
    sum += 0.15 * sum;
  cout << "Name = " << name << endl;
  cout << "Number of units consumed = " << n << endl;
  cout << "Total Bill = " << sum << endl;
}
