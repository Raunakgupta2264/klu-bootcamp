import { useState, useRef, useEffect, useCallback } from 'react';
import {
    Box,
    TextField,
    IconButton,
    Typography,
    Paper,
    Avatar,
    Chip,
    Collapse,
    Fade,
    CircularProgress,
    Tooltip,
    keyframes,
} from '@mui/material';
import SendIcon from '@mui/icons-material/Send';
import SmartToyIcon from '@mui/icons-material/SmartToy';
import PersonIcon from '@mui/icons-material/Person';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';
import ExpandMoreIcon from '@mui/icons-material/ExpandMore';
import ExpandLessIcon from '@mui/icons-material/ExpandLess';
import SourceIcon from '@mui/icons-material/Description';
import FiberManualRecordIcon from '@mui/icons-material/FiberManualRecord';
import { sendMessage, getHealth } from '../services/api';

/* ───────────────── keyframe animations ───────────────── */
const pulseGlow = keyframes`
  0%, 100% { box-shadow: 0 0 8px rgba(0,188,212,0.3); }
  50%      { box-shadow: 0 0 20px rgba(0,188,212,0.6); }
`;

const float = keyframes`
  0%, 100% { transform: translateY(0px); }
  50%      { transform: translateY(-6px); }
`;

const dotBounce = keyframes`
  0%, 80%, 100% { transform: scale(0); }
  40%           { transform: scale(1); }
`;

const slideUp = keyframes`
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: translateY(0); }
`;

const gradientShift = keyframes`
  0%   { background-position: 0% 50%; }
  50%  { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
`;

/* ───────────────── sub-components ───────────────── */

function TypingIndicator() {
    return (
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, p: 2, pl: 7 }}>
            <Avatar
                sx={{
                    width: 32, height: 32,
                    bgcolor: 'primary.dark',
                    animation: `${pulseGlow} 2s ease-in-out infinite`,
                }}
            >
                <SmartToyIcon sx={{ fontSize: 18 }} />
            </Avatar>
            <Paper
                sx={{
                    display: 'flex', gap: 0.6, px: 2, py: 1.5,
                    bgcolor: 'background.paper',
                    border: '1px solid',
                    borderColor: 'divider',
                    borderRadius: 3,
                }}
            >
                {[0, 1, 2].map((i) => (
                    <Box
                        key={i}
                        sx={{
                            width: 8, height: 8,
                            borderRadius: '50%',
                            bgcolor: 'primary.main',
                            animation: `${dotBounce} 1.4s ease-in-out ${i * 0.16}s infinite both`,
                        }}
                    />
                ))}
            </Paper>
        </Box>
    );
}

function MessageBubble({ message, index }) {
    const isUser = message.role === 'user';
    const [showSources, setShowSources] = useState(false);

    return (
        <Fade in timeout={400 + index * 80}>
            <Box
                sx={{
                    display: 'flex',
                    justifyContent: isUser ? 'flex-end' : 'flex-start',
                    gap: 1.5,
                    px: { xs: 1, sm: 3 },
                    mb: 1.5,
                    animation: `${slideUp} 0.4s ease-out`,
                }}
            >
                {!isUser && (
                    <Avatar
                        sx={{
                            width: 36, height: 36, mt: 0.5,
                            bgcolor: 'primary.dark',
                            border: '2px solid',
                            borderColor: 'primary.main',
                            transition: 'all 0.3s ease',
                            '&:hover': {
                                transform: 'scale(1.1)',
                                boxShadow: '0 0 16px rgba(0,188,212,0.4)',
                            },
                        }}
                    >
                        <SmartToyIcon sx={{ fontSize: 20 }} />
                    </Avatar>
                )}

                <Box sx={{ maxWidth: '72%' }}>
                    <Paper
                        elevation={0}
                        sx={{
                            p: 2,
                            borderRadius: isUser ? '18px 18px 4px 18px' : '18px 18px 18px 4px',
                            bgcolor: isUser
                                ? 'linear-gradient(135deg, #7C4DFF 0%, #651FFF 100%)'
                                : 'background.paper',
                            background: isUser
                                ? 'linear-gradient(135deg, #7C4DFF 0%, #651FFF 100%)'
                                : undefined,
                            border: isUser ? 'none' : '1px solid',
                            borderColor: isUser ? 'transparent' : 'rgba(255,255,255,0.06)',
                            transition: 'all 0.3s ease',
                            '&:hover': {
                                transform: 'translateY(-1px)',
                                boxShadow: isUser
                                    ? '0 6px 24px rgba(124,77,255,0.3)'
                                    : '0 6px 24px rgba(0,0,0,0.3)',
                            },
                        }}
                    >
                        <Typography
                            variant="body1"
                            sx={{
                                color: isUser ? '#fff' : 'text.primary',
                                whiteSpace: 'pre-wrap',
                                wordBreak: 'break-word',
                            }}
                        >
                            {message.content}
                        </Typography>
                    </Paper>

                    {/* Source chips for AI messages */}
                    {!isUser && message.sources && message.sources.length > 0 && (
                        <Box sx={{ mt: 1 }}>
                            <Chip
                                icon={<SourceIcon sx={{ fontSize: 14 }} />}
                                label={`${message.sources.length} sources`}
                                size="small"
                                variant="outlined"
                                onClick={() => setShowSources(!showSources)}
                                deleteIcon={showSources ? <ExpandLessIcon /> : <ExpandMoreIcon />}
                                onDelete={() => setShowSources(!showSources)}
                                sx={{
                                    borderColor: 'rgba(0,188,212,0.3)',
                                    color: 'text.secondary',
                                    fontSize: '0.75rem',
                                    height: 28,
                                    cursor: 'pointer',
                                    transition: 'all 0.2s ease',
                                    '&:hover': {
                                        borderColor: 'primary.main',
                                        bgcolor: 'rgba(0,188,212,0.08)',
                                    },
                                }}
                            />
                            <Collapse in={showSources}>
                                <Box sx={{ mt: 1, display: 'flex', flexDirection: 'column', gap: 0.8 }}>
                                    {message.sources.map((src, i) => (
                                        <Paper
                                            key={i}
                                            elevation={0}
                                            sx={{
                                                p: 1.5,
                                                bgcolor: 'rgba(0,188,212,0.05)',
                                                border: '1px solid rgba(0,188,212,0.12)',
                                                borderRadius: 2,
                                                transition: 'all 0.2s ease',
                                                '&:hover': {
                                                    bgcolor: 'rgba(0,188,212,0.1)',
                                                },
                                            }}
                                        >
                                            <Typography variant="caption" sx={{ color: 'primary.light', fontWeight: 600 }}>
                                                {src.source}
                                            </Typography>
                                            <Typography variant="caption" sx={{ color: 'text.secondary', display: 'block', mt: 0.3 }}>
                                                {src.content}
                                            </Typography>
                                        </Paper>
                                    ))}
                                </Box>
                            </Collapse>
                        </Box>
                    )}
                </Box>

                {isUser && (
                    <Avatar
                        sx={{
                            width: 36, height: 36, mt: 0.5,
                            bgcolor: 'secondary.dark',
                            border: '2px solid',
                            borderColor: 'secondary.main',
                            transition: 'all 0.3s ease',
                            '&:hover': { transform: 'scale(1.1)' },
                        }}
                    >
                        <PersonIcon sx={{ fontSize: 20 }} />
                    </Avatar>
                )}
            </Box>
        </Fade>
    );
}

/* ────────────────── suggested questions ────────────────── */
const SUGGESTIONS = [
    'What is the leave policy at TechCorp?',
    'How many sick leaves do I get?',
    'What are the company benefits?',
    'Tell me about the work from home policy',
];

function EmptyState({ onSuggestionClick }) {
    return (
        <Box
            sx={{
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
                justifyContent: 'center',
                height: '100%',
                gap: 3,
                px: 3,
            }}
        >
            <Box sx={{ animation: `${float} 3s ease-in-out infinite` }}>
                <Avatar
                    sx={{
                        width: 80, height: 80,
                        bgcolor: 'transparent',
                        border: '3px solid',
                        borderColor: 'primary.main',
                        animation: `${pulseGlow} 3s ease-in-out infinite`,
                    }}
                >
                    <AutoAwesomeIcon sx={{ fontSize: 40, color: 'primary.main' }} />
                </Avatar>
            </Box>

            <Box sx={{ textAlign: 'center' }}>
                <Typography
                    variant="h4"
                    sx={{
                        background: 'linear-gradient(135deg, #00BCD4 0%, #7C4DFF 100%)',
                        backgroundClip: 'text',
                        WebkitBackgroundClip: 'text',
                        WebkitTextFillColor: 'transparent',
                        backgroundSize: '200% 200%',
                        animation: `${gradientShift} 4s ease infinite`,
                        mb: 1,
                    }}
                >
                    TechCorp AI Assistant
                </Typography>
                <Typography variant="body1" color="text.secondary" sx={{ maxWidth: 420 }}>
                    I can help you with company policies, leave details, benefits, and more.
                    Ask me anything!
                </Typography>
            </Box>

            <Box
                sx={{
                    display: 'flex',
                    flexWrap: 'wrap',
                    gap: 1.2,
                    justifyContent: 'center',
                    maxWidth: 520,
                }}
            >
                {SUGGESTIONS.map((q, i) => (
                    <Chip
                        key={i}
                        label={q}
                        variant="outlined"
                        onClick={() => onSuggestionClick(q)}
                        sx={{
                            borderColor: 'rgba(0,188,212,0.25)',
                            color: 'text.secondary',
                            py: 2.5,
                            px: 0.5,
                            fontSize: '0.85rem',
                            cursor: 'pointer',
                            transition: 'all 0.25s ease',
                            '&:hover': {
                                borderColor: 'primary.main',
                                bgcolor: 'rgba(0,188,212,0.1)',
                                color: 'primary.light',
                                transform: 'translateY(-2px)',
                                boxShadow: '0 4px 12px rgba(0,188,212,0.15)',
                            },
                        }}
                    />
                ))}
            </Box>
        </Box>
    );
}

/* ════════════════════════════════════════════════════════════
   MAIN CHAT PAGE
   ════════════════════════════════════════════════════════════ */
export default function ChatPage() {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const [sessionId, setSessionId] = useState(null);
    const [health, setHealth] = useState(null);  // null = checking, true/false
    const scrollRef = useRef(null);

    /* ---------- health check ---------- */
    useEffect(() => {
        let cancelled = false;
        (async () => {
            try {
                await getHealth();
                if (!cancelled) setHealth(true);
            } catch {
                if (!cancelled) setHealth(false);
            }
        })();
        return () => { cancelled = true; };
    }, []);

    /* ---------- auto-scroll ---------- */
    useEffect(() => {
        scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: 'smooth' });
    }, [messages, loading]);

    /* ---------- send handler ---------- */
    const handleSend = useCallback(async (text) => {
        const question = (text || input).trim();
        if (!question || loading) return;

        setInput('');
        setMessages((prev) => [...prev, { role: 'user', content: question }]);
        setLoading(true);

        try {
            const data = await sendMessage(question, sessionId);
            setSessionId(data.session_id);
            setMessages((prev) => [
                ...prev,
                { role: 'ai', content: data.answer, sources: data.sources },
            ]);
        } catch (err) {
            setMessages((prev) => [
                ...prev,
                { role: 'ai', content: `⚠️ Error: ${err.message}` },
            ]);
        } finally {
            setLoading(false);
        }
    }, [input, loading, sessionId]);

    const handleKeyDown = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSend();
        }
    };

    /* ─────────────────── render ─────────────────── */
    return (
        <Box
            sx={{
                height: '100vh',
                display: 'flex',
                flexDirection: 'column',
                bgcolor: 'background.default',
                overflow: 'hidden',
            }}
        >
            {/* ── HEADER ── */}
            <Paper
                elevation={0}
                sx={{
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'space-between',
                    px: 3,
                    py: 1.5,
                    borderBottom: '1px solid',
                    borderColor: 'rgba(255,255,255,0.06)',
                    bgcolor: 'rgba(17,24,39,0.85)',
                    backdropFilter: 'blur(12px)',
                    zIndex: 10,
                }}
            >
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                    <Avatar
                        sx={{
                            width: 40, height: 40,
                            background: 'linear-gradient(135deg, #00BCD4, #7C4DFF)',
                            transition: 'transform 0.3s ease',
                            '&:hover': { transform: 'rotate(15deg) scale(1.1)' },
                        }}
                    >
                        <SmartToyIcon />
                    </Avatar>
                    <Box>
                        <Typography variant="h6" sx={{ fontSize: '1.05rem', lineHeight: 1.2 }}>
                            TechCorp AI
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                            Powered by Qwen · RAG Agent
                        </Typography>
                    </Box>
                </Box>

                <Tooltip title={health === true ? 'Backend connected' : health === false ? 'Backend offline' : 'Checking...'}>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 0.8 }}>
                        <FiberManualRecordIcon
                            sx={{
                                fontSize: 10,
                                color: health === true ? 'success.main' : health === false ? 'error.main' : 'text.secondary',
                                animation: health === true ? `${pulseGlow} 2s ease-in-out infinite` : undefined,
                            }}
                        />
                        <Typography variant="caption" color="text.secondary">
                            {health === true ? 'Online' : health === false ? 'Offline' : 'Checking…'}
                        </Typography>
                    </Box>
                </Tooltip>
            </Paper>

            {/* ── MESSAGES AREA ── */}
            <Box
                ref={scrollRef}
                sx={{
                    flex: 1,
                    overflowY: 'auto',
                    py: 2,
                    '&::-webkit-scrollbar': { width: 6 },
                    '&::-webkit-scrollbar-track': { bgcolor: 'transparent' },
                    '&::-webkit-scrollbar-thumb': {
                        bgcolor: 'rgba(255,255,255,0.1)',
                        borderRadius: 3,
                        '&:hover': { bgcolor: 'rgba(255,255,255,0.2)' },
                    },
                }}
            >
                {messages.length === 0 && !loading ? (
                    <EmptyState onSuggestionClick={(q) => handleSend(q)} />
                ) : (
                    messages.map((msg, i) => <MessageBubble key={i} message={msg} index={i} />)
                )}
                {loading && <TypingIndicator />}
            </Box>

            {/* ── INPUT AREA ── */}
            <Paper
                elevation={0}
                sx={{
                    p: 2,
                    borderTop: '1px solid',
                    borderColor: 'rgba(255,255,255,0.06)',
                    bgcolor: 'rgba(17,24,39,0.85)',
                    backdropFilter: 'blur(12px)',
                }}
            >
                <Box
                    sx={{
                        display: 'flex',
                        alignItems: 'flex-end',
                        gap: 1.5,
                        maxWidth: 860,
                        mx: 'auto',
                    }}
                >
                    <TextField
                        fullWidth
                        multiline
                        maxRows={4}
                        placeholder="Ask me about TechCorp policies, leaves, benefits…"
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        onKeyDown={handleKeyDown}
                        disabled={loading}
                        variant="outlined"
                        sx={{
                            '& .MuiOutlinedInput-root': {
                                bgcolor: 'rgba(255,255,255,0.03)',
                            },
                        }}
                    />
                    <Tooltip title="Send (Enter)">
                        <span>
                            <IconButton
                                onClick={() => handleSend()}
                                disabled={!input.trim() || loading}
                                sx={{
                                    width: 48,
                                    height: 48,
                                    background: input.trim()
                                        ? 'linear-gradient(135deg, #00BCD4, #7C4DFF)'
                                        : 'rgba(255,255,255,0.05)',
                                    color: '#fff',
                                    transition: 'all 0.3s ease',
                                    '&:hover': {
                                        transform: 'scale(1.08)',
                                        boxShadow: '0 4px 20px rgba(0,188,212,0.4)',
                                    },
                                    '&.Mui-disabled': {
                                        color: 'rgba(255,255,255,0.2)',
                                    },
                                }}
                            >
                                {loading ? <CircularProgress size={22} sx={{ color: 'primary.main' }} /> : <SendIcon />}
                            </IconButton>
                        </span>
                    </Tooltip>
                </Box>
                <Typography
                    variant="caption"
                    color="text.secondary"
                    sx={{ display: 'block', textAlign: 'center', mt: 1, opacity: 0.5 }}
                >
                    TechCorp AI can make mistakes. Verify important information.
                </Typography>
            </Paper>
        </Box>
    );
}
