#!/usr/bin/perl
use strict;
use warnings;

# Sample text containing email addresses
my $text = 'Contact us at support@example.com or sales@company.org for more information. 
You can also reach John at john.doe@mail.net or Mary at mary123@website.co.uk.';

# Regular expression to match email addresses
my $email_regex = qr/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/;

# Find all email addresses in the text
my @emails = ($text =~ /$email_regex/g);

# Print the found email addresses
print "Found email addresses:\n";
foreach my $email (@emails) {
    print "- $email\n";
}