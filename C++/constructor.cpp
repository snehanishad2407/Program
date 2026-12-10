#include<iostream>
using namespace std; 
 
 class student {
    int roll;
    public:
    student(int r){
        roll=r;
        cout<<r<<endl;
    
    }
};
int main(){
    student s1(101);
    return 0;
}
