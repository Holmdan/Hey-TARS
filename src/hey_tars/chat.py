from .model import create_deepseek_model
from .personality import PersonalityConfig
from .prompt import build_personality_prompt


def main() -> None:
    model = create_deepseek_model()
    system_prompt = build_personality_prompt(PersonalityConfig())

    print("Hey TARS 已启动。输入“退出”结束聊天。")

    while True:
        user_input = input("你：").strip()

        if user_input == "退出":
            print("TARS：下次见。")
            break

        if not user_input:
            continue

        response = model.invoke(
            [
                ("system", system_prompt),
                ("human", user_input),
            ]
        )
        print(f"TARS：{response.content}")


if __name__ == "__main__":
    main()
