/*Q2-Construct a C++ program that removes a specific character from a given string and 
return the updated string.  
Typical Input: computer science is the future  
Typical Output: compuer science is he fuure */
#include<iostream>
using namespace std;
int main()
{
    string s;
    cout<<"Enter the string\n";
    getline(cin,s);
    char c;
    cout<<"Enter the character u want to remove\n";
    cin>>c;
    int j=0;
    for(int i=0;s[i]!='\0';i++)
    {
        if(s[i]!=c)
        {
            cout<<s[i];
        }
    }
    cout<<endl;
    
}
