def scan_card(image):
    raise NotImplementedError


def add_scanned_card_to_queue(card_id, quantity=1, foil=False):
    raise NotImplementedError


def add_scanned_card_to_collection(user_id, card_id, quantity=1, foil=False):
    raise NotImplementedError


def get_scan_queue():
    raise NotImplementedError


def update_scan_queue_entry(entry_id, quantity, foil):
    raise NotImplementedError


def remove_from_scan_queue(entry_id):
    raise NotImplementedError


def clear_scan_queue():
    raise NotImplementedError


def commit_scan_queue(user_id):
    raise NotImplementedError