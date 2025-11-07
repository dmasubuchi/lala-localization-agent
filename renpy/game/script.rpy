# LALA Sample Ren'Py Script
# This is a sample visual novel script for testing the localization pipeline

# Define characters
define narrator = Character("Narrator")
define protagonist = Character("Alex")
define friend = Character("Sam")
define elder = Character("Professor")

# The game starts here
label start:

    "Welcome to LALA Localization Demo!"

    "This is a sample visual novel to demonstrate the AI-powered translation pipeline."

    protagonist "Hello! My name is Alex."

    protagonist "I'm so excited to be here!"

    friend "Hey Alex! Long time no see!"

    friend "How have you been?"

    protagonist "I've been great, thanks for asking!"

    protagonist "What about you, Sam?"

    friend "Pretty good! I've been working on an interesting project."

    elder "Excuse me, students."

    elder "I hope I'm not interrupting your conversation."

    protagonist "Not at all, Professor! Please join us."

    elder "Thank you. I wanted to discuss your research proposal."

    elder "Your work shows great promise and attention to detail."

    protagonist "Thank you so much! I really appreciate your guidance."

    friend "See? I told you it was good!"

    narrator "And so, their conversation continued late into the afternoon..."

    menu:
        "What should Alex do next?"

        "Continue talking with friends":
            jump continue_talk

        "Go to the library":
            jump library

        "Head home":
            jump home

label continue_talk:
    protagonist "I'd love to hear more about your project, Sam."

    friend "Sure! It's about localization technology..."

    "The End (Continue Path)"
    return

label library:
    narrator "Alex heads to the university library."

    protagonist "Time to do some research!"

    "The End (Library Path)"
    return

label home:
    protagonist "I think I'll head home for today."

    narrator "Alex walks home, thinking about the day's events."

    "The End (Home Path)"
    return

# Japanese translation
translate japanese strings:
    old "Alex heads to the university library."
    new "アレックスは大学図書館へ向かいます。"

    old "Alex walks home, thinking about the day's events."
    new "アレックスは家路を歩きながら、その日の出来事に思いを巡らせた。"

    old "And so, their conversation continued late into the afternoon..."
    new "そして、彼らの会話は午後遅くまで続きました"

    old "Continue talking with friends"
    new "友達と語り続けようよ！"

    old "Excuse me, students."
    new "すみません、皆さん。"

    old "Go to the library"
    new "図書館に行きましょう"

    old "Head home"
    new "帰ってください"

    old "Hello! My name is Alex."
    new "こんにちは！私はアレックスです。"

    old "Hey Alex! Long time no see!"
    new "アレックスさん！久しぶりですね！"

    old "How have you been?"
    new "お元気ですか？"

    old "I hope I'm not interrupting your conversation."
    new "お邪魔していますか？"

    old "I think I'll head home for today."
    new "今日、家に帰ります。"

    old "I'd love to hear more about your project, Sam."
    new "サムさんのプロジェクトについてもっと詳しく教えていただけますか？"

    old "I'm so excited to be here!"
    new "ここにいるのがとても楽しみなんです！"

    old "I've been great, thanks for asking!"
    new "とても順調でした、お尋ねくださってありがとうございます！"

    old "Not at all, Professor! Please join us."
    new "全く構いません、先生！どうぞお気軽にお越しください。"

    old "Pretty good! I've been working on an interesting project."
    new "とても良くできました！興味深いプロジェクトに取り組んでいます。"

    old "See? I told you it was good!"
    new "見てごらん！おっしゃっていたの、とても良いのよ！"

    old "Sure! It's about localization technology..."
    new "もちろんです！ローカリゼーション技術についてです。"

    old "Thank you so much! I really appreciate your guidance."
    new "ありがとうございます！ご指導を頂けることに対して大変感謝しています。"

    old "Thank you. I wanted to discuss your research proposal."
    new "ありがとうございます。あなたの研究計画についてご相談させていただきたかったのですが。"

    old "The End (Continue Path)"
    new "終了（続行します）"

    old "The End (Home Path)"
    new "終わり（ホームパス）"

    old "The End (Library Path)"
    new "終わり（図書館の道）"

    old "This is a sample visual novel to demonstrate the AI-powered translation pipeline."
    new "これはAIを活用した翻訳パイプラインを示すためのサンプルビジュアルノベルです。"

    old "Time to do some research!"
    new "研究を始める時です！"

    old "Welcome to LALA Localization Demo!"
    new "ようこそLALAローカリゼーションデモへ！"

    old "What about you, Sam?"
    new "サムはどう？"

    old "What should Alex do next?"
    new "アレックスは次に何をすればよいですか？"

    old "Your work shows great promise and attention to detail."
    new "お仕事は大変な可能性を秘めており、細かいところまで丁寧にされていますね。"

