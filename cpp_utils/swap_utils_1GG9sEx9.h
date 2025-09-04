#ifndef SWAP_UTILS_H
#define SWAP_UTILS_H

// 交换两个变量的值的模板函数
template<typename T>
void swap_values(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
}

#endif // SWAP_UTILS_H