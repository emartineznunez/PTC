class Pokemon:

    def __init__(self, nombre, tipo, vida_max, ataques):
        self.nombre = nombre
        self.tipo = tipo

        self.nivel = 1
        self.experiencia = 0

        self.vida_max = vida_max
        self.vida_actual = vida_max

        # ataques = {"Placaje": {"danho": 20, "pp": 35}}
        self.ataques = ataques

    def mostrar_estado(self):
        print(f"{self.nombre} ({self.tipo})")
        print(f"Nivel: {self.nivel}")
        print(f"Experiencia: {self.experiencia}")
        print(f"PS: {self.vida_actual}/{self.vida_max}")
        print(f"Ataques:")
        for ataque in self.ataques:
            print(f"   {ataque:12s}: {self.ataques[ataque]['danho']} [pp={self.ataques[ataque]['pp']}]")
        print("")

    def ganar_experiencia(self, puntos):
        self.experiencia += puntos
        print(f"{self.nombre} gana {puntos} PX")

        while self.experiencia >= self.nivel * 100:
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.vida_max += 10
        self.vida_actual = self.vida_max

        print(f"¡{self.nombre} sube al nivel {self.nivel}!")
        
        # la subida de nivel tambien mejora ligeramente el danho de cada ataque
        for ataque in self.ataques:
            self.ataques[ataque]["danho"] += max(round(0.1*self.ataques[ataque]["danho"]),1)

    def recibir_danho(self, danho):
        self.vida_actual -= danho

        if self.vida_actual < 0:
            self.vida_actual = 0

        print(f"{self.nombre} recibe {danho} puntos de danho")

        if self.vida_actual == 0:
            print(f"{self.nombre} se ha debilitado")

    def atacar(self, objetivo, nombre_ataque):

        if nombre_ataque not in self.ataques:
            print("Ataque no disponible")
            return

        ataque = self.ataques[nombre_ataque]

        if ataque["pp"] <= 0:
            print(f"{nombre_ataque} no tiene PP")
            return

        ataque["pp"] -= 1

        danho = ataque["danho"]

        print(
            f"{self.nombre} usa {nombre_ataque} contra {objetivo.nombre}"
        )

        objetivo.recibir_danho(danho)

    def curar(self):
        self.vida_actual = self.vida_max
        print(f"{self.nombre} recupera toda su vida")
