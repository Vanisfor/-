#include <iostream>
#include <queue>
#include <string>

using namespace std;

struct BiTNode {
    int data;
    BiTNode* lchild;
    BiTNode* rchild;

    BiTNode(int val) : data(val), lchild(nullptr), rchild(nullptr) {}
};

using BiTree = BiTNode*; // BiTree pointer type

BiTree CreateBiTree(){
    int val;
    cin >> val;
    if (val == -1) return nullptr; // Using -1 to indicate null node
    BiTree root = new BiTNode(val);
    root->lchild = CreateBiTree();
    root->rchild = CreateBiTree();
    return root;
}


void PreOrder(BiTree T){
    if (T){
    cout << T->data << " ";
    PreOrder(T->lchild);
    PreOrder(T->rchild);
    }
}

void InOrder(BiTree T){
    if (T){
    InOrder(T->lchild);
    cout << T->data << " ";
    InOrder(T->rchild);
    }
}

int main(){
    BiTree T = CreateBiTree();
    InOrder(T);
    cout << endl;
    return 0;
}

// #include <iostream>
// #include <vector>
// #include <string>
// using namespace std;

// bool isSubsequence(const string& s, const string& w) {
//     int i = 0, j = 0;
//     while (i < s.size() && j < w.size()) {
//         if (s[i] == w[j]) {
//             j++;
//         }
//         i++;
//     }
//     return j == w.size();
// }

// int main() {
//     string s = "abcdefjhkskdkasbjdja";
//     vector<string> words = {"a", "bb", "acd", "ace"};

//     int count = 0;
//     for (const auto& w : words) {
//         if (isSubsequence(s, w)) {
//             count++;
//         }
//     }

//     cout << count << endl;   // ��ȷ�����3
//     return 0;
// }
