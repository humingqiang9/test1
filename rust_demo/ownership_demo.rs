fn main() {
    // 1. 栈上的数据拷贝
    let x = 5;
    let y = x; // i32是Copy trait，这里拷贝了x的值
    println!("x = {}, y = {}", x, y); // 这里仍然可以使用x

    // 2. 堆上的数据移动
    let s1 = String::from("hello");
    let s2 = s1; // String不是Copy trait，这里s1的所有权被移动到s2
    // println!("s1 = {}", s1); // 这行代码会编译错误，因为s1不再有效
    println!("s2 = {}", s2); // 只能使用s2

    // 3. 克隆（深拷贝）
    let s3 = String::from("world");
    let s4 = s3.clone(); // 显式克隆堆上的数据
    println!("s3 = {}, s4 = {}", s3, s4); // 现在s3和s4都可以使用

    // 4. 函数调用与所有权
    let s = String::from("hello"); // s 进入作用域

    takes_ownership(s); // s 的值被移动到函数内部，s在此之后不再有效

    let x = 5; // x 进入作用域

    makes_copy(x); // x 被拷贝到函数内部，x在此之后仍然可以使用
    println!("x is still valid: {}", x);

    // 5. 函数返回与所有权
    let s5 = gives_ownership(); // gives_ownership 将返回值移给 s5
    println!("s5 owns: {}", s5);

    let s6 = String::from("take it back");
    let s7 = takes_and_gives_back(s6); // s6被移动到函数中，函数返回值再移给s7
    println!("s7 owns: {}", s7);
} // s5, s7 在这里离开作用域并调用 `drop`。s6已经移动，所以不会被释放。

fn takes_ownership(some_string: String) { // some_string 进入作用域
    println!("took ownership of: {}", some_string);
} // some_string 在这里离开作用域并调用 `drop`，内存被释放。

fn makes_copy(some_integer: i32) { // some_integer 进入作用域
    println!("made a copy of: {}", some_integer);
} // some_integer 在这里离开作用域，没有特殊操作。

fn gives_ownership() -> String {
    let some_string = String::from("I'm yours!");
    some_string // 返回值将所有权移给调用者
}

fn takes_and_gives_back(a_string: String) -> String {
    a_string // 返回值将所有权移给调用者
}