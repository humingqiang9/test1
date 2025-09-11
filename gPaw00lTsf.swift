import Foundation

struct Point: CustomStringConvertible {
    var x: Double
    var y: Double
    
    init(x: Double, y: Double) {
        self.x = x
        self.y = y
    }
    
    var description: String {
        return "Point(x: \(x), y: \(y))"
    }
}