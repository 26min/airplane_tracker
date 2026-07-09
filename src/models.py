
class Aircraft:
    _call_sign: str
    _origin_country: str
    _velocity: float
    _bar_altitude: float

    def __init__(self, call_sign, origin_country, velocity, bar_altitude):
        self.call_sign = call_sign
        self.origin_country = origin_country
        self.velocity = velocity
        self.bar_altitude = bar_altitude

    # incapsulation and validation

    @property
    def call_sign(self) -> str:
        return self._call_sign

    @call_sign.setter
    def call_sign(self, value) -> None:
        if value is None or str(value).strip() == "":
            self._call_sign = "UNKNOWN"
        else:
            self._call_sign = str(value).strip()

    @property
    def origin_country(self) -> str:
        return self._origin_country

    @origin_country.setter
    def origin_country(self, value) -> None:
        if value is None or str(value).strip() == "":
            self._origin_country = "UNKNOWN"
        else:
            self._origin_country = str(value).strip()

    @property
    def velocity(self) -> float:
        return self._velocity

    @velocity.setter
    def velocity(self, value) -> None:
        if value is None:
            self._velocity = 0.0
        else:
            try:
                parsed_value = float(value)
                if parsed_value >= 0:
                    self._velocity = parsed_value
                else:
                    self._velocity = 0.0
            except (ValueError, TypeError):
                self._velocity = 0.0

    @property
    def bar_altitude(self) -> float:
        return self._bar_altitude

    @bar_altitude.setter
    def bar_altitude(self, value) -> None:
        if value is None:
            self._bar_altitude = 0.0
        else:
            try:
                self._bar_altitude = float(value)
            except (ValueError, TypeError):
                self._bar_altitude = 0.0

    # Magic methods

    def __lt__(self, other):
        return self.bar_altitude < other.bar_altitude

    def __eq__(self, other):
        if not isinstance(other, Aircraft):
            return False

        return (self.bar_altitude == other.bar_altitude) and (
            self.velocity == other.velocity
        )

    # json
    # object to dict
    def to_dict(self):
        return {
            "call_sign": self.call_sign,
            "origin_country": self.origin_country,
            "velocity": self.velocity,
            "bar_altitude": self.bar_altitude,
        }

    # create object from dict
    @classmethod
    def from_dict(cls, data):
        return cls(
            call_sign=data.get("call_sign"),
            origin_country=data.get("origin_country"),
            velocity=data.get("velocity"),
            bar_altitude=data.get("bar_altitude"),
        )

    # final answer
    def __repr__(self) -> str:
        return f"Aircraft (Callsign:'{self.call_sign}', Country: {self.origin_country}, Speed: {self.velocity} m/s, Alt: {self.bar_altitude} m)"
