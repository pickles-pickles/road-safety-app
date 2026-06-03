import {createSlice, PayloadAction} from '@reduxjs/toolkit';
import type {Trip} from '../../services/api/tripsApi';

type TripState = {
  activeTrip?: Trip;
  history: Trip[];
};

const initialState: TripState = {
  history: [],
};

const tripSlice = createSlice({
  name: 'trip',
  initialState,
  reducers: {
    setActiveTrip(state, action: PayloadAction<Trip | undefined>) {
      state.activeTrip = action.payload;
    },
    setTripHistory(state, action: PayloadAction<Trip[]>) {
      state.history = action.payload;
    },
  },
});

export const {setActiveTrip, setTripHistory} = tripSlice.actions;
export default tripSlice.reducer;
