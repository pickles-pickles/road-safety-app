import AsyncStorage from '@react-native-async-storage/async-storage';

const memory = new Map<string, string>();

export const storage = {
  getString(key: string): string | undefined {
    return memory.get(key);
  },
  set(key: string, value: string): void {
    memory.set(key, value);
    void AsyncStorage.setItem(key, value);
  },
  delete(key: string): void {
    memory.delete(key);
    void AsyncStorage.removeItem(key);
  },
  async hydrate(keys: string[]): Promise<void> {
    const values = await AsyncStorage.multiGet(keys);
    values.forEach(([key, value]) => {
      if (value !== null) {
        memory.set(key, value);
      }
    });
  },
};
