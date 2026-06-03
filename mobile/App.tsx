import React from 'react';
import {SafeAreaView, Text, View} from 'react-native';
import {Provider} from 'react-redux';
import {store} from './src/store/store';

export default function App() {
  return (
    <Provider store={store}>
      <SafeAreaView>
        <View>
          <Text>Driver Safety</Text>
          <Text>Trip tracking scaffold is ready.</Text>
        </View>
      </SafeAreaView>
    </Provider>
  );
}
