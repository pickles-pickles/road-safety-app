import {createSlice, PayloadAction} from '@reduxjs/toolkit';
import {storage} from '../../storage/mmkv';

type AuthState = {
  accessToken?: string;
  refreshToken?: string;
};

const initialState: AuthState = {
  accessToken: storage.getString('auth.accessToken'),
  refreshToken: storage.getString('auth.refreshToken'),
};

const authSlice = createSlice({
  name: 'auth',
  initialState,
  reducers: {
    setTokens(state, action: PayloadAction<{access: string; refresh: string}>) {
      state.accessToken = action.payload.access;
      state.refreshToken = action.payload.refresh;
      storage.set('auth.accessToken', action.payload.access);
      storage.set('auth.refreshToken', action.payload.refresh);
    },
    clearTokens(state) {
      state.accessToken = undefined;
      state.refreshToken = undefined;
      storage.delete('auth.accessToken');
      storage.delete('auth.refreshToken');
    },
  },
});

export const {setTokens, clearTokens} = authSlice.actions;
export default authSlice.reducer;
