"""Research-only reference mapper: normalized evidence, not a text classifier or sales gate."""
from dataclasses import dataclass
from typing import Optional
@dataclass(frozen=True)
class Facts:
    named_payer: bool = False
    buyer_need: bool = False
    paid_intent: bool = False
    demand_signal: bool = False
    vendor_offer: bool = False
    procurement_need: bool = False
    reciprocal_commitment: bool = False
    budget: Optional[bool] = None
    authority: Optional[bool] = None
    timing: Optional[bool] = None
    current_catalog_fit: Optional[bool] = None
    noncommercial: bool = False
    restricted: bool = False

def classify(f: Facts):
    buyer = f.named_payer and f.buyer_need and f.paid_intent
    roles = [r for r, present in (("BUYER", buyer), ("VENDOR", f.vendor_offer),
                                ("CHANNEL", f.reciprocal_commitment)) if present]
    direction = ("BOTH" if buyer and f.vendor_offer else "INBOUND" if buyer
                 else "OUTBOUND" if f.vendor_offer else "UNKNOWN")
    if f.restricted:
        stage, action = "RESTRICTED", "RESPECT"
    elif f.noncommercial:
        stage, action = "NONCOMMERCIAL", "RESPECT"
    elif buyer:
        if f.budget is False:
            stage, action = "PROSPECT", "REASSESS_FUNDING"
        elif f.current_catalog_fit is False:
            stage, action = "BUYER_DEMAND", "ASSESS_DELIVERY"
        else:
            stage, action = "QUALIFIED_BUYER", "PURSUE"
    elif f.reciprocal_commitment:
        stage, action = "CHANNEL", "ASSESS_TERMS"
    elif f.vendor_offer and f.procurement_need:
        stage, action = "PROCUREMENT", "BUY_EVAL"
    elif f.demand_signal or f.buyer_need:
        stage, action = "PROSPECT", "QUALIFY"
    elif f.vendor_offer:
        stage, action = "VENDOR_ONLY", "CLOSE"
    else:
        stage, action = "HYPOTHESIS", "DISCOVER"
    return dict(roles=roles, proposed_direction=direction, stage=stage,
                action=action, buyer_evidenced=buyer,
                qualified_revenue=stage=="QUALIFIED_BUYER",
                bant={"budget":f.budget,"authority":f.authority,
                      "need":True if f.buyer_need else None,"timeline":f.timing},
                cash_received=None, execution_authorized=False)
