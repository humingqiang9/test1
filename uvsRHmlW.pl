#!/usr/bin/perl
use strict;
use warnings;

# 定义日志文件和输出文件
my $log_file = $ARGV[0] || 'application.log';
my $output_file = $ARGV[1] || 'error_report.txt';

# 用于存储错误计数的哈希
my %error_counts = ();

# 打开日志文件
open(my $fh, '<', $log_file) or die "Could not open file '$log_file' $!";

# 逐行读取日志文件
while (my $line = <$fh>) {
    chomp $line;
    # 检查行中是否包含 "ERROR" 关键字
    if ($line =~ /\bERROR\b/) {
        # 尝试从错误日志中提取错误类型，例如 "ERROR [DatabaseConnection]"
        # 如果没有指定类型，则归类为 "UNKNOWN"
        my $error_type = "UNKNOWN";
        if ($line =~ /\bERROR\s*\[([^\]]+)\]/) {
            $error_type = $1;
        }
        # 增加对应错误类型的计数
        $error_counts{$error_type}++;
    }
}

# 关闭日志文件
close $fh;

# 将统计结果写入输出文件
open(my $out_fh, '>', $output_file) or die "Could not open file '$output_file' $!";
print $out_fh "Error Type\t\tCount\n";
print $out_fh "----------\t\t-----\n";
for my $type (sort keys %error_counts) {
    print $out_fh "$type\t\t$error_counts{$type}\n";
}
close $out_fh;

print "Error report generated: $output_file\n";