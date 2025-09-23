def init_state():
	state = {
		"1": {
			"Oversikt": {
				"journalpostnummer": "JPxx",
				"gårds- og bruksnr": "xx/xx",
			},
			"Første tabell": {
				"Forslagsstiller": "Navn Etternavn",
				"Mottatt dato": "xx.xx.xxxx",
				"Dagens arealbruk og formål": "Lang beskrivelse av dagens arealbruk og formål",
				"Gjeldende planer": "Kommuneplanens arealdel (KPA)",
				"Innspill, foreslått formål": "Boligformål",
			},
			"Hoved tabell": {
				"Vann og vassdrag": {"Konsekvenser": "", "Vurdering": ""},
				"Drikkevann": {"Konsekvenser": "", "Vurdering": ""},
				"Beredskaps- og ulykkesrisiko": {"Konsekvenser": "", "Vurdering": ""},
				"Statlige planretningslinjer for arealbruk og mobilitet": {"Konsekvenser": "", "Vurdering": ""},
				"Naturmangfold": {"Konsekvenser": "", "Vurdering": ""},
				"Landbruk": {"Konsekvenser": "", "Vurdering": ""},
				"Mineralressurser": {"Konsekvenser": "", "Vurdering": ""},
				"Kulturminner/kulturmiljø": {"Konsekvenser": "", "Vurdering": ""},
				"Friluftsliv": {"Konsekvenser": "", "Vurdering": ""},
				"Støy- og luftforurensing": {"Konsekvenser": "", "Vurdering": ""},
				"Forurensning": {"Konsekvenser": "", "Vurdering": ""},
				"Oppvekstsvilkår og aktiviteter": {"Konsekvenser": "", "Vurdering": ""},
				"Sosial infrastruktur": {"Konsekvenser": "", "Vurdering": ""},
				"Landskap": {"Konsekvenser": "", "Vurdering": ""},
				"Teknisk infrastruktur": {"Konsekvenser": "", "Vurdering": ""},
			},
		},
	}
	return state