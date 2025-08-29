import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np

def create_model(input_dim):
    """创建一个简单的神经网络模型"""
    model = models.Sequential([
        layers.Dense(16, activation='relu', input_shape=(input_dim,)),
        layers.Dense(8, activation='relu'),
        layers.Dense(1, activation='sigmoid')  # 二分类输出
    ])

    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    return model

def generate_dummy_data(num_samples, input_dim):
    """生成虚拟的训练数据"""
    X = np.random.rand(num_samples, input_dim)
    y = np.random.randint(0, 2, size=(num_samples, 1))
    return X, y

def main():
    input_dim = 20
    num_samples = 1000

    # 生成数据
    X_train, y_train = generate_dummy_data(num_samples, input_dim)
    X_test, y_test = generate_dummy_data(int(num_samples * 0.2), input_dim)

    # 创建模型
    model = create_model(input_dim)
    print(model.summary())

    # 训练模型
    history = model.fit(X_train, y_train,
                        epochs=10,
                        batch_size=32,
                        validation_split=0.2,
                        verbose=1)

    # 评估模型
    loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f'Test Loss: {loss:.4f}')
    print(f'Test Accuracy: {accuracy:.4f}')

if __name__ == '__main__':
    main()