#!/bin/bash

# УСТАНОВКА ВСЕХ ЗАВИСИМОСТЕЙ COSYVOICE РАЗОМ

echo "🔥 УСТАНОВКА ВСЕХ ЗАВИСИМОСТЕЙ ОДНОЙ КОМАНДОЙ"
echo "=============================================="
echo ""

if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  venv не активирован!"
    exit 1
fi

echo "Устанавливаю ВСЕ зависимости из CosyVoice requirements.txt..."
echo "(это займёт 5-10 минут, но БОЛЬШЕ НЕ БУДЕТ ОШИБОК)"
echo ""

# Устанавливаем ВСЕ что нужно для CosyVoice (кроме того что требует Python 3.10+)
pip install \
    conformer==0.3.2 \
    diffusers==0.29.0 \
    gdown==5.1.0 \
    HyperPyYAML==1.2.2 \
    inflect==7.0.0 \
    librosa==0.10.1 \
    lightning==2.2.4 \
    matplotlib==3.7.5 \
    modelscope==1.18.0 \
    networkx==3.1 \
    omegaconf==2.3.0 \
    onnx==1.16.0 \
    onnxruntime==1.16.3 \
    openai-whisper==20231117 \
    protobuf==4.25.1 \
    pyarrow==18.1.0 \
    pydantic==2.7.0 \
    rich==13.7.1 \
    soundfile==0.12.1 \
    tensorboard==2.14.0 \
    wget==3.2 \
    cn2an==0.5.22 \
    pypinyin==0.50.0 \
    jieba==0.42.1 \
    g2p-en==2.1.0 \
    pyworld==0.3.4

echo ""
echo "✅ ВСЕ ЗАВИСИМОСТИ УСТАНОВЛЕНЫ!"
echo ""
echo "Перезапустите бота: python run.py"
