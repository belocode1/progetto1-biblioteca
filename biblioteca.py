# ============================================================
# Gestione Biblioteca Digitale
# ============================================================


# ------------------------------------------------------------
# PARTE 1 – Variabili e tipi di dati
# ------------------------------------------------------------

titolo = "Il Signore degli Anelli"
copie = 5
prezzo_medio = 18.90
disponibile = True

print("=== PARTE 1: Variabili e tipi di dati ===")
print(f"Titolo:       {titolo}  ({type(titolo).__name__})")
print(f"Copie:        {copie}  ({type(copie).__name__})")
print(f"Prezzo medio: {prezzo_medio}  ({type(prezzo_medio).__name__})")
print(f"Disponibile:  {disponibile}  ({type(disponibile).__name__})")


# ------------------------------------------------------------
# PARTE 2 – Strutture dati
# ------------------------------------------------------------

print("\n=== PARTE 2: Strutture dati ===")

# Lista di titoli
lista_titoli = [
    "Il Signore degli Anelli",
    "1984",
    "Il Nome della Rosa",
    "Harry Potter e la Pietra Filosofale",
    "Il Piccolo Principe",
]
print("Lista titoli:", lista_titoli)

# Dizionario titolo → copie disponibili
catalogo = {
    "Il Signore degli Anelli": 3,
    "1984": 2,
    "Il Nome della Rosa": 4,
    "Harry Potter e la Pietra Filosofale": 5,
    "Il Piccolo Principe": 6,
}
print("Catalogo (titolo: copie):", catalogo)

# Insieme degli utenti registrati
utenti_registrati = {"Mario Rossi", "Giulia Bianchi", "Luca Verdi", "Sara Neri"}
print("Utenti registrati:", utenti_registrati)


# ------------------------------------------------------------
# PARTE 3 – Classi e OOP
# ------------------------------------------------------------

class Libro:
    def __init__(self, titolo, autore, anno, copie_disponibili):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili

    def info(self):
        return (
            f'"{self.titolo}" di {self.autore} ({self.anno}) '
            f"– copie disponibili: {self.copie_disponibili}"
        )


class Utente:
    def __init__(self, nome, eta, id_utente):
        self.nome = nome
        self.eta = eta
        self.id_utente = id_utente

    def scheda(self):
        print(f"Utente #{self.id_utente}: {self.nome}, {self.eta} anni")


class Prestito:
    def __init__(self, utente, libro, giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni

    def dettagli(self):
        print(
            f"Prestito → Utente: {self.utente.nome} (#{self.utente.id_utente}) | "
            f'Libro: "{self.libro.titolo}" | Giorni: {self.giorni}'
        )


# ------------------------------------------------------------
# PARTE 4 – Funzionalità
# ------------------------------------------------------------

def presta_libro(utente, libro, giorni):
    if libro.copie_disponibili >= 1:
        libro.copie_disponibili -= 1
        prestito = Prestito(utente, libro, giorni)
        print(f'Prestito registrato: "{libro.titolo}" → {utente.nome} per {giorni} giorni.')
        return prestito
    else:
        print(f'Errore: "{libro.titolo}" non ha copie disponibili.')
        return None


# Creazione libri
libro1 = Libro("Il Signore degli Anelli", "J.R.R. Tolkien", 1954, 3)
libro2 = Libro("1984", "George Orwell", 1949, 2)
libro3 = Libro("Il Nome della Rosa", "Umberto Eco", 1980, 1)

# Creazione utenti
utente1 = Utente("Mario Rossi", 30, "U001")
utente2 = Utente("Giulia Bianchi", 25, "U002")
utente3 = Utente("Luca Verdi", 40, "U003")

print("\n=== PARTE 4: Simulazione prestiti ===")

prestiti = []

p1 = presta_libro(utente1, libro1, 14)
if p1:
    prestiti.append(p1)

p2 = presta_libro(utente2, libro2, 7)
if p2:
    prestiti.append(p2)

p3 = presta_libro(utente3, libro3, 21)
if p3:
    prestiti.append(p3)

# Tentativo su libro senza copie (libro3 aveva 1 sola copia)
p4 = presta_libro(utente1, libro3, 10)

# Riepilogo copie disponibili
print("\n--- Copie disponibili aggiornate ---")
for libro in [libro1, libro2, libro3]:
    print(" ", libro.info())

# Dettagli prestiti effettuati
print("\n--- Dettagli prestiti ---")
for p in prestiti:
    p.dettagli()
