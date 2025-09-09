pub struct User {
    name: String,
    age: u32,
}

impl User {
    // Создание нового пользователя
    pub fn new(name: String, age: u32) -> User {
        User { name, age }
    }
    
    // Получение имени пользователя
    pub fn get_name(&self) -> &str {
        &self.name
    }
    
    // Получение возраста пользователя
    pub fn get_age(&self) -> u32 {
        self.age
    }
    
    // Увеличение возраста пользователя
    pub fn birthday(&mut self) {
        self.age += 1;
    }
}

fn main() {
    let mut user = User::new("John".to_string(), 30);
    println!("User: {}, Age: {}", user.get_name(), user.get_age());
    
    user.birthday();
    println!("After birthday: User: {}, Age: {}", user.get_name(), user.get_age());
}
