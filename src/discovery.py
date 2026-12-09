"""Discovery definition reference: deterministic triage of normalized evidence, not a crawler or LLM."""
from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass(frozen=True)
class Evidence:
    ref: str
    claim: str
    observed_on: date

@dataclass(frozen=True)
class Discovery:
    entity: str
    evidence: tuple[Evidence, ...]
    signal: bool = False
    pain: bool = False
    payer_identified: bool = False
    paid_request: bool = False
    open_solicitation: bool = False
    vendor_offer: bool = False
    procurement_need: bool = False
    reciprocal_offer: bool = False
    economic_asset_or_saving: bool = False
    budget: Optional[bool] = None
    authority: Optional[bool] = None
    catalog_fit: Optional[bool] = None
    eligible: Optional[bool] = None
    deadline: Optional[date] = None
    restricted: bool = False

def triage(d: Discovery, as_of: date):
    if not d.entity.strip():
        raise ValueError("entity required")
    if not d.evidence or any(not e.ref.strip() or not e.claim.strip() or e.observed_on > as_of for e in d.evidence):
        raise ValueError("dated source evidence required")
    if d.paid_request and not d.payer_identified:
        # A paid request with unresolved payer is demand research, not a qualified buyer.
        direct = False
    else:
        direct = d.paid_request and d.payer_identified and d.pain
    solicitation = d.open_solicitation and d.payer_identified and d.pain
    expired = d.deadline is not None and d.deadline < as_of
    roles = [k for k,v in (("BUYER",direct or solicitation),("VENDOR",d.vendor_offer),
                           ("CHANNEL",d.reciprocal_offer)) if v]
    inbound = direct or solicitation
    direction = ("BOTH" if inbound and d.vendor_offer else "INBOUND" if inbound
                 else "OUTBOUND" if d.vendor_offer else "UNKNOWN")
    # A separate buyer role does not disappear because a counterparty also sells.
    if d.restricted:
        stage, lane, tier, action = "RESTRICTED","NONE",0,"RESPECT_DECISION"
    elif (direct or solicitation) and (expired or d.eligible is False):
        stage,lane,tier,action = "CLOSED_OR_INELIGIBLE_EVENT","DEMAND",0,"ARCHIVE_EVENT"
    elif direct or solicitation:
        stage = "QUALIFIED_BUYER" if direct else "ACTIONABLE_DEMAND"
        lane,tier = "DEMAND",4 if direct else 3
        action = ("CLARIFY_FUNDING" if d.budget is False else
                  "ASSESS_DELIVERY_AND_RESPOND" if d.catalog_fit is False else
                  "RESPOND_AND_QUALIFY" if direct else "ASSESS_AND_PURSUE_SOLICITATION")
    elif d.reciprocal_offer:
        stage,lane,tier,action = "CHANNEL","CHANNEL",2,"VERIFY_TERMS_AND_INTRODUCTION"
    elif d.vendor_offer and d.procurement_need:
        stage,lane,tier,action = "PROCUREMENT","PROCUREMENT",2,"COMPARE_PROCUREMENT"
    elif d.economic_asset_or_saving:
        stage,lane,tier,action = "ECONOMIC_VALUE_CANDIDATE","ASSET_OR_SAVING",2,"VALIDATE_NET_VALUE"
    elif d.pain:
        stage,lane,tier,action = "EVIDENCED_PAIN","DISCOVERY",2,"FIND_PAYER_AND_PAID_DEMAND"
    elif d.signal or d.paid_request or d.open_solicitation:
        stage,lane,tier,action = "SIGNAL","DISCOVERY",1,"INVESTIGATE_SPECIFIC_SIGNAL"
    elif d.vendor_offer:
        stage,lane,tier,action = "VENDOR_ONLY","PROCUREMENT",0,"CLOSE"
    else:
        stage,lane,tier,action = "UNSUPPORTED","DISCOVERY",0,"NO_FOLLOWUP_WITHOUT_NEW_EVIDENCE"
    qualified = stage == "QUALIFIED_BUYER" and d.budget is not False and d.catalog_fit is not False
    days = (d.deadline-as_of).days if d.deadline else None
    # Unknown deadline is not a penalty. Urgency is secondary to supported stage.
    urgent = lane=="DEMAND" and tier>=3 and days is not None and 0<=days<=7
    return {"entity":d.entity,"stage":stage,"lane":lane,"evidence_tier":tier,
            "priority_key":(tier,int(urgent)), "roles":roles,
            "proposed_direction":direction,"executed_direction":None,
            "qualified_revenue":qualified,"action":action,
            "budget":d.budget,"authority":d.authority,"catalog_fit":d.catalog_fit,
            "deadline":d.deadline.isoformat() if d.deadline else None,
            "source_refs":list(dict.fromkeys(e.ref for e in d.evidence)),
            "cash_received":None,"expected_net_value":None}

def prioritize(items, as_of):
    """Rank within each lane; no fake comparison between distinct economic mechanisms."""
    lanes={}
    for d in items:
        r=triage(d,as_of)
        lanes.setdefault(r["lane"],[]).append(r)
    for rows in lanes.values():
        rows.sort(key=lambda r:r["priority_key"],reverse=True)
    return lanes
