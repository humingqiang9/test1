#!/usr/bin/perl
use strict;
use warnings;

# Sample text containing emails
my $text = "Contact us at support@example.com or sales@company.org for more info. 
Invalid emails like @invalid.com or user@.com should not match.
Another valid one is user123@sub.domain.co.uk.";

# Regular expression to match email addresses
# This regex looks for sequences that look like typical email addresses.
my @emails = $text =~ /([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})/g;

print "Found emails:\n";
foreach my $email (@emails) {
    print "$email\n";
}