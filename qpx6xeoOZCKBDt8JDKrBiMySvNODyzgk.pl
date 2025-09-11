#!/usr/bin/perl
use strict;
use warnings;

# Читаем весь ввод в скалярную переменную
my $text = do { local $/; <STDIN> };

# Регулярное выражение для поиска email-адресов
# Это базовое выражение, реальные валидаторы могут быть сложнее
my @emails = $text =~ /[\w\.\-]+@[\w\.\-]+\.\w+/g;

# Выводим найденные адреса
print "Найденные email-адреса:\n";
foreach my $email (@emails) {
    print "$email\n";
}