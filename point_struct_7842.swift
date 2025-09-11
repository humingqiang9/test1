import Foundation

struct Point {
    var x: Double
    var y: Double
    
    init(x: Double, y: Double) {
        self.x = x
        self.y = y
    }
    
    func description() -> String {
        return "Point(x: \(x), y: \(y))"
    }
}

// Example usage
let point = Point(x: 5.0, y: 3.0)
print(point.description())