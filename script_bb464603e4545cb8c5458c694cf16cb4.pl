#!/usr/bin/perl
use strict;
use warnings;

# Скрипт для поиска email-адресов в тексте
# Читаем весь ввод
my $text = do { local $/; <STDIN> };

# Регулярное выражение для поиска email
# Это базовое выражение, реальные валидаторы могут быть сложнее
my @emails = $text =~ /[\w\.\-]+@[\w\.\-]+\.\w+/g;

# Выводим найденные адреса
print "Найденные email-адреса:\n";
foreach my $email (@emails) {
    print "$email\n";
}