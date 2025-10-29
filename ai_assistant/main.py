import subprocess
import os

def run_ollama(prompt: str, model: str = "llama3"):
    """
    调用本地 Ollama 模型并返回结果
    """
    try:
        # 明确指定 UTF-8 编码防止 Windows GBK 报错
        result = subprocess.run(
            ["ollama", "run", model],
            input=f"请使用中文回答：{prompt}",
            capture_output=True,
            text=True,
            encoding="utf-8",  # ✅ 强制以 UTF-8 编码读写
            errors="ignore"    # 忽略异常字符，避免 UnicodeDecodeError
        )

        if result.returncode != 0:
            print("❌ 模型执行出错：", result.stderr)
            return None

        return result.stdout.strip()

    except FileNotFoundError:
        print("⚠️ 未找到 ollama 命令，请确保 Ollama 已安装并能在命令行运行。")
        return None
    except Exception as e:
        print(f"⚠️ 出现异常：{e}")
        return None


def main():
    print("🤖 本地AI助手已启动（Ollama + Python）")
    print("请输入你的任务指令，比如：读取桌面 Excel 文件并优化内容。")

    while True:
        try:
            prompt = input("\n👉 请输入指令（或输入 exit 退出）：")
            if prompt.lower() in ["exit", "quit"]:
                print("🛑 程序已退出。")
                break

            print("\n📤 正在调用本地模型，请稍等...\n")
            response = run_ollama(prompt)

            if response:
                print("📥 模型输出：\n")
                print(response)
            else:
                print("⚠️ 没有收到模型返回结果。")

        except KeyboardInterrupt:
            print("\n🛑 用户中断，程序退出。")
            break
        except Exception as e:
            print(f"⚠️ 出现错误：{e}")


if __name__ == "__main__":
    main()
