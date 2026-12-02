import data
import sender_stand_request


def get_new_user_token():
    response = sender_stand_request.post_new_user()
    return response.json()["authToken"]


def get_kit_body(name):
    current_kit_body = data.kit_body.copy()
    current_kit_body["name"] = name
    return current_kit_body


def positive_assert(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(
        kit_body,
        auth_token
    )

    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(
        kit_body,
        auth_token
    )

    assert response.status_code == 400


def test_create_kit_1_character():
    positive_assert(get_kit_body("a"))


def test_create_kit_511_characters():
    positive_assert(get_kit_body("a" * 511))


def test_create_kit_0_characters():
    negative_assert_code_400(get_kit_body(""))


def test_create_kit_512_characters():
    negative_assert_code_400(get_kit_body("a" * 512))


def test_create_kit_special_characters():
    positive_assert(get_kit_body("\"№%@\","))


def test_create_kit_spaces():
    positive_assert(get_kit_body(" A Aaa "))


def test_create_kit_numbers():
    positive_assert(get_kit_body("123"))


def test_create_kit_without_name():
    kit_body = data.kit_body.copy()
    kit_body.pop("name")
    negative_assert_code_400(kit_body)


def test_create_kit_number_type():
    negative_assert_code_400(get_kit_body(123))