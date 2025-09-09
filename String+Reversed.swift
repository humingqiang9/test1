import Foundation

extension String {
    /// 反转字符串
    /// - Returns: 反转后的新字符串
    func reversed() -> String {
        return String(self.reversed())
    }
}

// 使用示例
let originalString = "Hello, Swift!"
let reversedString = originalString.reversed()
print("Original: \(originalString)")
print("Reversed: \(reversedString)")