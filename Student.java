public class Student {
    // 学生属性
    private String name;
    private int age;
    private String studentId;
    private double gpa;
    
    // 构造函数
    public Student() {
        this.name = "";
        this.age = 0;
        this.studentId = "";
        this.gpa = 0.0;
    }
    
    public Student(String name, int age, String studentId, double gpa) {
        this.name = name;
        this.age = age;
        this.studentId = studentId;
        this.gpa = gpa;
    }
    
    // Getter方法
    public String getName() {
        return name;
    }
    
    public int getAge() {
        return age;
    }
    
    public String getStudentId() {
        return studentId;
    }
    
    public double getGpa() {
        return gpa;
    }
    
    // Setter方法
    public void setName(String name) {
        this.name = name;
    }
    
    public void setAge(int age) {
        if (age > 0) {
            this.age = age;
        }
    }
    
    public void setStudentId(String studentId) {
        this.studentId = studentId;
    }
    
    public void setGpa(double gpa) {
        if (gpa >= 0.0 && gpa <= 4.0) {
            this.gpa = gpa;
        }
    }
    
    // 其他方法
    public void study() {
        System.out.println(name + " is studying.");
    }
    
    public void attendClass() {
        System.out.println(name + " is attending class.");
    }
    
    public String getGradeLevel() {
        if (gpa >= 3.5) {
            return "Excellent";
        } else if (gpa >= 3.0) {
            return "Good";
        } else if (gpa >= 2.0) {
            return "Average";
        } else {
            return "Below Average";
        }
    }
    
    // toString方法
    @Override
    public String toString() {
        return "Student{" +
                "name='" + name + '\'' +
                ", age=" + age +
                ", studentId='" + studentId + '\'' +
                ", gpa=" + gpa +
                '}';
    }
    
    // main方法用于测试
    public static void main(String[] args) {
        Student student1 = new Student("Alice", 20, "S001", 3.8);
        Student student2 = new Student("Bob", 19, "S002", 3.2);
        
        System.out.println(student1);
        System.out.println("Grade Level: " + student1.getGradeLevel());
        student1.study();
        student1.attendClass();
        
        System.out.println("\n" + student2);
        System.out.println("Grade Level: " + student2.getGradeLevel());
        student2.study();
    }
}