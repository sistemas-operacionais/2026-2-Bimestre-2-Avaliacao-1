package main

import (
	"reflect"
	"testing"
)

func TestExtractCodes(t *testing.T) {
	tests := []struct {
		name string
		text string
		want []string
	}{
		{name: "texto comum", text: "Chamado CH-2048 aberto", want: []string{"CH-2048"}},
		{name: "pontuação ao redor", text: "(CH-0007)", want: []string{"CH-0007"}},
		{name: "prefixo alfanumérico", text: "XCH-2048", want: []string{}},
		{name: "dígito extra", text: "CH-20480", want: []string{}},
		{name: "letra no código", text: "CH-20A8", want: []string{}},
		{name: "texto vazio", text: "", want: []string{}},
		{name: "códigos no começo e fim", text: "CH-1234 e CH-5678", want: []string{"CH-1234", "CH-5678"}},
		{name: "códigos repetidos", text: "CH-1111, CH-1111", want: []string{"CH-1111", "CH-1111"}},
		{name: "underscore separador", text: "_CH-2048_", want: []string{"CH-2048"}},
		{name: "letra acentuada antes", text: "éCH-1234", want: []string{}},
		{name: "letra acentuada depois", text: "CH-1234é", want: []string{}},
		{name: "algarismo Unicode adjacente", text: "CH-1234١", want: []string{}},
		{name: "algarismos Unicode no código", text: "CH-１２３４", want: []string{}},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			got := ExtractCodes(test.text)
			if !reflect.DeepEqual(got, test.want) {
				t.Errorf("ExtractCodes(%q) = %v; want %v", test.text, got, test.want)
			}
		})
	}
}
