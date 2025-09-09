import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'customDateFormat'
})
export class CustomDateFormatPipe implements PipeTransform {

  transform(value: any, ...args: any[]): any {
    if (!value) return '';

    // 尝试将输入值转换为 Date 对象
    const date = new Date(value);
    if (isNaN(date.getTime())) {
      // 如果不是有效日期，返回原始值或空字符串
      return value;
    }

    // 定义选项来格式化日期
    const options: Intl.DateTimeFormatOptions = {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: false
    };

    // 使用浏览器的 Intl API 进行格式化
    // 你可以根据需要修改 'zh-CN' 或传递不同的 locale
    return new Intl.DateTimeFormat('zh-CN', options).format(date);
  }

}