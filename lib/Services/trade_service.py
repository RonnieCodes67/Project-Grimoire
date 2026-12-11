def send_trade_request(sender_id, receiver_id, offered_cards, requested_cards):
    raise NotImplementedError


def confirm_trade_completion(trade_id, user_id):
    raise NotImplementedError


def get_trade_history(user_id):
    raise NotImplementedError


def get_trade_details(trade_id):
    raise NotImplementedError


def accept_trade_request(trade_id):
    raise NotImplementedError


def decline_trade_request(trade_id):
    raise NotImplementedError


def cancel_trade_request(trade_id):
    raise NotImplementedError