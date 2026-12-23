package main

import (
	"regexp"
	"unicode"
	"unicode/utf8"
)

var candidatePattern = regexp.MustCompile(`CH-[0-9]{4}`)

// ExtractCodes returns valid CH identifiers found in text.
func ExtractCodes(text string) []string {
	locations := candidatePattern.FindAllStringIndex(text, -1)
	codes := make([]string, 0, len(locations))

	for _, location := range locations {
		start, end := location[0], location[1]
		if hasAlphanumericBefore(text, start) || hasAlphanumericAfter(text, end) {
			continue
		}
		codes = append(codes, text[start:end])
	}

	return codes
}

func hasAlphanumericBefore(text string, index int) bool {
	if index == 0 {
		return false
	}

	r, _ := utf8.DecodeLastRuneInString(text[:index])
	return unicode.IsLetter(r) || unicode.IsDigit(r)
}

func hasAlphanumericAfter(text string, index int) bool {
	if index == len(text) {
		return false
	}

	r, _ := utf8.DecodeRuneInString(text[index:])
	return unicode.IsLetter(r) || unicode.IsDigit(r)
}
