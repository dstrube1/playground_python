#validateRecords.py
# Validate records
"""
Given a list of records, look for duplicates and invalid values

"""

from datetime import datetime

def validate(data): #: list[dict] | None) -> : dict:
	"""
	First, for each item in the list, put the data into a dict with these keys:
		event_id
		order_id
		customer_id
		updated_at
		status
		amount_cents
	Whenever an event_id is added, check to make sure it doesn't already exist in the dict
	Whenever an amount_cents is added, check to make sure its value is positive (or zero?)
	"""
	my_outer_dict = {}
	for item in data:
		if item["customer_id"] is None:
			print("Invalid customer_id")
			rejected_events.append(item["event_id"])
			continue
		dt = datetime.fromisoformat(item["updated_at"])
		item["updated_at"] = dt
		amount_cents = item["amount_cents"]
		
		if amount_cents < 0:
			print("Invalid amount: " + str(amount_cents) + "; skipping...")
			rejected_events.append(item["event_id"])
			continue
		#if my_outer_dict.get(item["event_id"]):
		#	print("Duplicate: " + item["event_id"])
		#	# Not rejecting it as it may represent a retry or update
		my_outer_dict.update({item.get("event_id") : item})
		seen_event_ids.add(item["event_id"])
		
	print("Inserted this many items into the dictionary: " + str(len(my_outer_dict)))
	for key in my_outer_dict:
		print("key: " + key + "; value: " + str(my_outer_dict[key]))
	
	


raw_events = [
    {"event_id": "evt-1", "order_id": "ord-100", "customer_id": "c-1", "updated_at": "2026-03-10T09:00:00Z", "status": "CREATED", "amount_cents": 2500},
    {"event_id": "evt-2", "order_id": "ord-100", "customer_id": "c-1", "updated_at": "2026-03-10T09:05:00Z", "status": "PAID", "amount_cents": 2500},
    {"event_id": "evt-3", "order_id": "ord-101", "customer_id": "c-2", "updated_at": "2026-03-10T09:10:00Z", "status": "CREATED", "amount_cents": -100},  # invalid amount
    {"event_id": "evt-2", "order_id": "ord-100", "customer_id": "c-1", "updated_at": "2026-03-10T09:05:00Z", "status": "PAID", "amount_cents": 2500},  # duplicate event_id
    {"event_id": "evt-4", "order_id": "ord-102", "customer_id": None,  "updated_at": "2026-03-10T09:15:00Z", "status": "PAID", "amount_cents": 4000},
]

seen_event_ids = set()
rejected_events = list()
latest_by_order = dict()
dt = datetime.fromisoformat("2026-03-10T09:05:00Z")

#print("Data: ", raw_events)
validate(raw_events)


"""

"""
