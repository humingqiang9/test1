class Person
  attr_accessor :name, :age

  def initialize(name, age)
    @name = name
    @age = age
  end

  def to_s
    "Person: #{@name}, Age: #{@age}"
  end
end

# Example usage:
# person = Person.new("Alice", 30)
# puts person
# puts "Name: #{person.name}"
# puts "Age: #{person.age}"
# person.age = 31
# puts "Updated age: #{person.age}"