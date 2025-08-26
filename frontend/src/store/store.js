import { configureStore } from '@reduxjs/toolkit';
import { persistStore, persistReducer } from 'redux-persist';
import storage from 'redux-persist/lib/storage';
import { combineReducers } from '@reduxjs/toolkit';

// Slices
import authSlice from './slices/authSlice';
import patientSlice from './slices/patientSlice';
import doctorSlice from './slices/doctorSlice';
import appointmentSlice from './slices/appointmentSlice';
import pharmacySlice from './slices/pharmacySlice';
import billingSlice from './slices/billingSlice';
import reportSlice from './slices/reportSlice';
import uiSlice from './slices/uiSlice';

// Persist configuration
const persistConfig = {
  key: 'root',
  storage,
  whitelist: ['auth', 'ui'], // Only persist auth and UI state
};

// Root reducer
const rootReducer = combineReducers({
  auth: authSlice,
  patients: patientSlice,
  doctors: doctorSlice,
  appointments: appointmentSlice,
  pharmacy: pharmacySlice,
  billing: billingSlice,
  reports: reportSlice,
  ui: uiSlice,
});

// Persisted reducer
const persistedReducer = persistReducer(persistConfig, rootReducer);

// Configure store
export const store = configureStore({
  reducer: persistedReducer,
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['persist/PERSIST', 'persist/REHYDRATE'],
      },
    }),
  devTools: process.env.NODE_ENV !== 'production',
});

// Persistor
export const persistor = persistStore(store);

// Types
export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
