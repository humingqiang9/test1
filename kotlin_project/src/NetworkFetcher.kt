import kotlinx.coroutines.*
import java.net.URL
import java.util.Scanner
import java.io.File
import kotlin.random.Random

// 模拟网络请求的挂起函数
suspend fun fetchData(url: String): String {
    return withContext(Dispatchers.IO) {
        try {
            val connection = URL(url).openStream()
            val scanner = Scanner(connection)
            val data = StringBuilder()
            while (scanner.hasNextLine()) {
                data.append(scanner.nextLine()).append("\n")
            }
            scanner.close()
            data.toString()
        } catch (e: Exception) {
            "Error fetching data: ${e.message}"
        }
    }
}

// 保存数据到文件的函数
fun saveToFile(data: String, filename: String) {
    try {
        File(filename).writeText(data)
        println("Data saved to $filename")
    } catch (e: Exception) {
        println("Error saving to file: ${e.message}")
    }
}

fun main() {
    // 启动协程
    runBlocking {
        val url = "https://httpbin.org/get" // 示例API
        println("Fetching data from $url...")

        // 并行发起多个网络请求
        val deferredData1 = async { fetchData(url) }
        val deferredData2 = async { fetchData("$url?param=1") }
        val deferredData3 = async { fetchData("$url?param=2") }

        // 等待所有请求完成
        val data1 = deferredData1.await()
        val data2 = deferredData2.await()
        val data3 = deferredData3.await()

        // 生成随机文件名
        val randomSuffix = Random.nextInt(1000, 9999)
        val filename = "NetworkResponse_$randomSuffix.kt"

        // 将结果保存到文件
        val combinedData = """
            // Response 1:
            $data1

            // Response 2:
            $data2

            // Response 3:
            $data3
        """.trimIndent()
        saveToFile(combinedData, filename)
    }
}