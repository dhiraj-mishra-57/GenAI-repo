import random

sample_tatoeba_rows = [
    {"id": "0", "translation": {"en": "Let's walk through the park before dinner.", "es": "Caminemos por el parque antes de cenar."}},
    {"id": "1", "translation": {"en": "Where can I park my car near the station?", "es": "¿Dónde puedo estacionar mi auto cerca de la estación?"}},
    {"id": "2", "translation": {"en": "Children are playing soccer in the city park.", "es": "Los niños están jugando fútbol en el parque de la ciudad."}},
    {"id": "3", "translation": {"en": "There are no parking spots left on this street.", "es": "No quedan lugares para estacionar en esta calle."}},
    {"id": "4", "translation": {"en": "We had a picnic under the big oak trees in the park.", "es": "Hicimos un picnic bajo los grandes robles del parque."}},
    {"id": "5", "translation": {"en": "Be careful when you park on a steep hill.", "es": "Ten cuidado cuando estaciones en una pendiente pronunciada."}},
    {"id": "6", "translation": {"en": "He parked his bicycle next to the fountain.", "es": "Él estacionó su bicicleta junto a la fuente."}},
    {"id": "7", "translation": {"en": "The amusement park opens at ten in the morning.", "es": "El parque de diversiones abre a las diez de la mañana."}},
    {"id": "8", "translation": {"en": "It took us twenty minutes to find a parking space.", "es": "Nos tomó veinte minutos encontrar un espacio para estacionar."}},
    {"id": "9", "translation": {"en": "She likes to read books on a bench in the park.", "es": "A ella le gusta leer libros en una banca del parque."}},
    {"id": "10", "translation": {"en": "You cannot park in front of the garage door.", "es": "No puedes estacionar frente a la puerta del garaje."}},
    {"id": "11", "translation": {"en": "They built a new dog park in our neighborhood.", "es": "Construyeron un nuevo parque para perros en nuestro vecindario."}},
    {"id": "12", "translation": {"en": "Let's park near the entrance so we don't have to walk far.", "es": "Estacionemos cerca de la entrada para no tener que caminar lejos."}},
    {"id": "13", "translation": {"en": "The botanical park has hundreds of native plants.", "es": "El parque botánico tiene cientos de plantas nativas."}},
    {"id": "14", "translation": {"en": "Parking is free in the garage on Sundays.", "es": "El estacionamiento es gratuito en el garaje los domingos."}},
    {"id": "15", "translation": {"en": "We met our friends at the park for an afternoon run.", "es": "Nos reunimos con nuestros amigos en el parque para correr por la tarde."}},
    {"id": "16", "translation": {"en": "Don't forget to put the car in park before turning it off.", "es": "No olvides poner el auto en estacionamiento antes de apagarlo."}},
    {"id": "17", "translation": {"en": "There is a small pond with ducks in the park.", "es": "Hay un pequeño estanque con patos en el parque."}},
    {"id": "18", "translation": {"en": "Parallel parking in tight spaces takes practice.", "es": "Estacionar en paralelo en espacios reducidos requiere práctica."}},
    {"id": "19", "translation": {"en": "The national park protects mountain trails and wildlife.", "es": "El parque nacional protege senderos de montaña y fauna silvestre."}},
    {"id": "20", "translation": {"en": "Where did you park the truck last night?", "es": "¿Dónde estacionaste la camioneta anoche?"}},
    {"id": "21", "translation": {"en": "Couples often take evening strolls around the park.", "es": "Las parejas suelen dar paseos por la tarde alrededor del parque."}},
    {"id": "22", "translation": {"en": "A sign says no parking here during rush hour.", "es": "Un letrero dice que está prohibido estacionar aquí en hora pico."}},
    {"id": "23", "translation": {"en": "The skate park is always busy after school.", "es": "El parque de patinaje siempre está lleno después de la escuela."}},
    {"id": "24", "translation": {"en": "We can park at the shopping center and walk over.", "es": "Podemos estacionar en el centro comercial y cruzar caminando."}},
    {"id": "25", "translation": {"en": "Autumn leaves cover the paths across the park.", "es": "Las hojas de otoño cubren los senderos del parque."}},
    {"id": "26", "translation": {"en": "This parking lot fills up quickly on weekends.", "es": "Este estacionamiento se llena rápido los fines de semana."}},
    {"id": "27", "translation": {"en": "I have to go to sleep.", "es": "Tengo que irme a dormir."}},
    {"id": "28", "translation": {"en": "Where is the nearest train station?", "es": "¿Dónde está la estación de tren más cercana?"}},
    {"id": "29", "translation": {"en": "The weather is very warm today.", "es": "Hoy hace mucho calor."}},
]

def generate_dataset():
    # Flatten nested "translation" dict into top-level keys
    translation_pairs = [
        {
            "id": row["id"],
            "translation.en": row["translation"]["en"],
            "translation.es": row["translation"]["es"],
        }
        for row in sample_tatoeba_rows
    ]

    # Shuffle reproducibly without mutating the original list
    rng = random.Random(1)
    rng.shuffle(translation_pairs)
    return sample_tatoeba_rows
