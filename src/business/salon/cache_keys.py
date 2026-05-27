from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class CACHE_KEY:

    SALON_STATE_0: str = "CUST-INIT"
    SALON_STATE_1: str = "T-BUSINESS"
    SALON_STATE_2: str = "T-SERVICE"
    SALON_STATE_3: str = "T-LOCATION"
    SALON_STATE_4: str = "T-SLOT"
    SALON_STATE_5: str = "T-SALON"
    SALON_STATE_6: str = "T-CONFIRM"
    SALON_STATE_7: str = "CUST-BOOK"

    
