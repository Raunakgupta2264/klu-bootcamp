import { createTheme } from '@mui/material/styles';

const theme = createTheme({
    palette: {
        mode: 'dark',
        primary: {
            main: '#00BCD4',
            light: '#4DD0E1',
            dark: '#0097A7',
        },
        secondary: {
            main: '#7C4DFF',
            light: '#B388FF',
            dark: '#651FFF',
        },
        background: {
            default: '#0A0E1A',
            paper: '#111827',
        },
        text: {
            primary: '#E2E8F0',
            secondary: '#94A3B8',
        },
        success: {
            main: '#10B981',
        },
        error: {
            main: '#EF4444',
        },
    },
    typography: {
        fontFamily: '"Inter", "Roboto", "Helvetica", "Arial", sans-serif',
        h4: {
            fontWeight: 700,
            letterSpacing: '-0.02em',
        },
        h6: {
            fontWeight: 600,
        },
        body1: {
            lineHeight: 1.7,
        },
        body2: {
            lineHeight: 1.6,
        },
    },
    shape: {
        borderRadius: 12,
    },
    components: {
        MuiButton: {
            styleOverrides: {
                root: {
                    textTransform: 'none',
                    fontWeight: 600,
                    borderRadius: 10,
                    transition: 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)',
                },
            },
        },
        MuiPaper: {
            styleOverrides: {
                root: {
                    backgroundImage: 'none',
                },
            },
        },
        MuiTextField: {
            styleOverrides: {
                root: {
                    '& .MuiOutlinedInput-root': {
                        borderRadius: 14,
                        transition: 'all 0.3s ease',
                        '&:hover': {
                            boxShadow: '0 0 0 2px rgba(0, 188, 212, 0.15)',
                        },
                        '&.Mui-focused': {
                            boxShadow: '0 0 0 3px rgba(0, 188, 212, 0.25)',
                        },
                    },
                },
            },
        },
        MuiChip: {
            styleOverrides: {
                root: {
                    transition: 'all 0.2s ease',
                },
            },
        },
    },
});

export default theme;
