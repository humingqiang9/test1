import 'dart:io';
import 'dart:convert';
import 'package:http/http.dart' as http;

/// 异步函数，用于从指定URL获取数据并将其保存到文件中。
/// 返回保存的文件名。
Future<String> fetchDataAndSave(String url) async {
  try {
    // 发送GET请求
    final response = await http.get(Uri.parse(url));

    // 检查响应状态码
    if (response.statusCode == 200) {
      // 解析JSON数据
      final data = json.decode(response.body);

      // 生成随机文件名
      final randomFileName = 'data_${DateTime.now().millisecondsSinceEpoch}.dart';

      // 将数据格式化为Dart代码字符串
      final dataString = 'final data = ${response.body};\n';

      // 将数据写入文件
      await File(randomFileName).writeAsString(dataString);

      print('数据已保存到文件: $randomFileName');
      return randomFileName; // 返回文件名
    } else {
      // 如果服务器响应错误，抛出异常
      throw HttpException('请求失败，状态码: ${response.statusCode}');
    }
  } on SocketException {
    // 网络错误处理
    throw Exception('网络连接失败，请检查网络设置。');
  } on HttpException catch (e) {
    // HTTP错误处理
    throw Exception('HTTP错误: $e');
  } catch (e) {
    // 其他错误处理
    throw Exception('获取数据时发生未知错误: $e');
  }
}